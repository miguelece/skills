# Examples: database access

One section per check, in the order `module.yaml` declares them. Each holds a
bad example that shows the defect the check states and a good example, the
nearest correct version, that does not trigger it. The code is invented for
the purpose and trimmed to the lines the check reads. Every database is
PostgreSQL at its default isolation level, and every function shown handles a
web request, so two runs of it can overlap. In the TypeScript examples `pool` is
a node-postgres connection pool and `prisma` a Prisma 7 client.

## database-access/stale-value-written-back

**Bad.** Two top-ups at once read the same balance, and the second to save
removes the first one's money:

```python
def top_up(account_id, amount):
    account = Account.objects.get(id=account_id)
    account.balance = account.balance + amount
    account.save()
```

**Good.** The database adds to whatever balance is stored at the time:

```python
def top_up(account_id, amount):
    Account.objects.filter(id=account_id).update(
        balance=F("balance") + amount)
```

## database-access/condition-stale-at-write

**Bad.** Two customers can both find the seat free, and the second takes it
from the first. The transaction does not stop that:

```typescript
async function bookSeat(seatId: number, userId: number) {
  await prisma.$transaction(async (tx) => {
    const seat = await tx.seat.findUniqueOrThrow({ where: { id: seatId } });
    if (seat.userId !== null) throw new SeatTaken();
    await tx.seat.update({ where: { id: seatId }, data: { userId } });
  });
}
```

**Good.** The update applies only while the seat is free, and the code checks
that it did:

```typescript
async function bookSeat(seatId: number, userId: number) {
  const { count } = await prisma.seat.updateMany({
    where: { id: seatId, userId: null },
    data: { userId },
  });
  if (count === 0) throw new SeatTaken();
}
```

## database-access/duplicate-after-lookup

**Bad.** Two requests with the same email can both find no subscriber and both
add one, since the table allows it:

```python
class Subscriber(models.Model):
    email = models.EmailField()

def subscribe(email):
    Subscriber.objects.get_or_create(email=email)
```

**Good.** The database refuses the second row, and `get_or_create` then returns
the first:

```python
class Subscriber(models.Model):
    email = models.EmailField(unique=True)

def subscribe(email):
    Subscriber.objects.get_or_create(email=email)
```

## database-access/related-writes-not-atomic

**Bad.** Each call on the pool commits by itself. If the second fails, the money
has left one account and reached no other:

```typescript
async function transfer(from: number, to: number, amount: number) {
  await pool.query(
    "UPDATE accounts SET balance = balance - $1 WHERE id = $2",
    [amount, from]);
  await pool.query(
    "UPDATE accounts SET balance = balance + $1 WHERE id = $2",
    [amount, to]);
}
```

Sending `BEGIN` through `pool.query` first would not help, since each call can
take another connection; that case is judged by
`write-outside-its-transaction`.

**Good.** Both updates are in one transaction, on one connection:

```typescript
async function transfer(from: number, to: number, amount: number) {
  const client = await pool.connect();
  try {
    await client.query("BEGIN");
    await client.query(
      "UPDATE accounts SET balance = balance - $1 WHERE id = $2",
      [amount, from]);
    await client.query(
      "UPDATE accounts SET balance = balance + $1 WHERE id = $2",
      [amount, to]);
    await client.query("COMMIT");
  } catch (error) {
    await client.query("ROLLBACK");
    throw error;
  } finally {
    client.release();
  }
}
```

## database-access/write-outside-its-transaction

**Bad.** The order is written through `db`, not `tx`. When adding the items
fails, the rollback leaves an order with none:

```go
func (s *Store) PlaceOrder(ctx context.Context, o Order) error {
	tx, err := s.db.BeginTx(ctx, nil)
	if err != nil {
		return err
	}
	defer tx.Rollback()
	if _, err := s.db.ExecContext(ctx,
		"INSERT INTO orders (id) VALUES ($1)", o.ID); err != nil {
		return err
	}
	if _, err := tx.ExecContext(ctx,
		"INSERT INTO items (order_id, sku) SELECT $1, unnest($2::text[])",
		o.ID, o.SKUs); err != nil {
		return err
	}
	return tx.Commit()
}
```

**Good.** Both writes go through `tx`:

```go
func (s *Store) PlaceOrder(ctx context.Context, o Order) error {
	tx, err := s.db.BeginTx(ctx, nil)
	if err != nil {
		return err
	}
	defer tx.Rollback()
	if _, err := tx.ExecContext(ctx,
		"INSERT INTO orders (id) VALUES ($1)", o.ID); err != nil {
		return err
	}
	if _, err := tx.ExecContext(ctx,
		"INSERT INTO items (order_id, sku) SELECT $1, unnest($2::text[])",
		o.ID, o.SKUs); err != nil {
		return err
	}
	return tx.Commit()
}
```

## database-access/partial-work-committed

**Bad.** Returning from the callback commits it, so a customer who has no
address is left with an order that can never be sent:

```typescript
async function placeOrder(userId: number) {
  return prisma.$transaction(async (tx) => {
    const order = await tx.order.create({ data: { userId } });
    const address = await tx.address.findFirst({ where: { userId } });
    if (!address) return { error: "no address" };
    await tx.shipment.create({
      data: { orderId: order.id, addressId: address.id },
    });
    return { order };
  });
}
```

**Good.** Throwing rolls the order back:

```typescript
async function placeOrder(userId: number) {
  return prisma.$transaction(async (tx) => {
    const order = await tx.order.create({ data: { userId } });
    const address = await tx.address.findFirst({ where: { userId } });
    if (!address) throw new NoAddress(userId);
    await tx.shipment.create({
      data: { orderId: order.id, addressId: address.id },
    });
    return { order };
  });
}
```

## database-access/query-per-item

**Bad.** A team with 500 members costs 501 queries:

```typescript
async function teamTasks(teamId: number) {
  const members = await prisma.user.findMany({ where: { teamId } });
  const tasks = [];
  for (const member of members) {
    tasks.push(...await prisma.task.findMany({
      where: { userId: member.id },
    }));
  }
  return tasks;
}
```

**Good.** One query fetches every member's tasks:

```typescript
async function teamTasks(teamId: number) {
  const members = await prisma.user.findMany({ where: { teamId } });
  return prisma.task.findMany({
    where: { userId: { in: members.map((member) => member.id) } },
  });
}
```

## database-access/relation-loaded-per-item

**Bad.** `book.author` runs a query the first time each book's is read, and the
catalogue keeps growing:

```python
class Book(models.Model):
    title = models.TextField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

def catalogue():
    return [(book.title, book.author.name) for book in Book.objects.all()]
```

**Good.** The authors come with the books, in the same query:

```python
class Book(models.Model):
    title = models.TextField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

def catalogue():
    books = Book.objects.select_related("author")
    return [(book.title, book.author.name) for book in books]
```
