# Examples: TypeScript error handling

One section per check, in the order `module.yaml` declares them. Each holds a
bad example that shows the defect the check states and a good example, the
nearest correct version, that does not trigger it. The code is invented for
the purpose and trimmed to the lines the check reads; every file shown is
production code. `db` stands for a database client whose queries return
promises that reject when the database cannot be reached.

## typescript-error-handling/promise-left-unhandled

**Bad.** The audit write runs in the background with no handler, and `void`
does not add one. `recordLogin`, opened, awaits a query and guards nothing:

```ts
async function recordLogin(userId: string): Promise<void> {
  await db.query("insert into logins (user_id) values ($1)", [userId]);
}

export async function login(userId: string): Promise<Session> {
  const session = await createSession(userId);
  void recordLogin(userId); // a failed insert is an unhandled rejection
  return session;
}
```

**Good.** The call still runs in the background, and its failure is logged:

```ts
export async function login(userId: string): Promise<Session> {
  const session = await createSession(userId);
  recordLogin(userId).catch((err: unknown) => {
    logger.error("login not recorded", { userId, err });
  });
  return session;
}
```

## typescript-error-handling/async-callback-discarded

**Bad.** `forEach` ignores the promise each callback returns, so the `catch`
around it never sees a failed query:

```ts
async function archiveAll(ids: string[]): Promise<void> {
  try {
    ids.forEach(async (id) => {
      await db.query("update orders set archived = true where id = $1", [id]);
    });
  } catch (err) {
    logger.error("archive failed", { err });
    throw err;
  }
}
```

**Good.** A loop awaits each query inside the `try`:

```ts
async function archiveAll(ids: string[]): Promise<void> {
  try {
    for (const id of ids) {
      await db.query("update orders set archived = true where id = $1", [id]);
    }
  } catch (err) {
    logger.error("archive failed", { err });
    throw err;
  }
}
```

## typescript-error-handling/express-rejection-not-forwarded

**Bad.** The lockfile resolves `express` to 4.21.2, which ignores the promise
the handler returns:

```ts
app.get("/orders/:id", async (req, res) => {
  const order = await db.query("select * from orders where id = $1", [
    req.params.id,
  ]);
  res.json(order);
});
```

**Good.** Under the same version, the handler passes the error to `next`:

```ts
app.get("/orders/:id", async (req, res, next) => {
  try {
    const order = await db.query("select * from orders where id = $1", [
      req.params.id,
    ]);
    res.json(order);
  } catch (err) {
    next(err);
  }
});
```

## typescript-error-handling/started-promises-awaited-in-turn

**Bad.** Both queries start at once. If the second fails while the first is
still running, nothing has attached a handler to it yet:

```ts
async function loadDashboard(userId: string): Promise<Dashboard> {
  const ordersPromise = db.query("select * from orders where user_id = $1", [userId]);
  const alertsPromise = db.query("select * from alerts where user_id = $1", [userId]);
  const orders = await ordersPromise;
  const alerts = await alertsPromise;
  return { orders, alerts };
}
```

**Good.** `Promise.all` handles both from the start, so either failure reaches
the caller:

```ts
async function loadDashboard(userId: string): Promise<Dashboard> {
  const [orders, alerts] = await Promise.all([
    db.query("select * from orders where user_id = $1", [userId]),
    db.query("select * from alerts where user_id = $1", [userId]),
  ]);
  return { orders, alerts };
}
```

## typescript-error-handling/returned-promise-escapes-catch

**Bad.** The function has returned before the request fails, so the fallback
never runs:

```ts
async function loadRates(): Promise<Rates> {
  try {
    return fetchRates(); // rejects after the try block has been left
  } catch (err) {
    logger.warn("using cached rates", { err });
    return cachedRates;
  }
}
```

**Good.** The promise is awaited inside the block:

```ts
async function loadRates(): Promise<Rates> {
  try {
    return await fetchRates();
  } catch (err) {
    logger.warn("using cached rates", { err });
    return cachedRates;
  }
}
```

In both, `fetchRates`, opened, awaits `fetch` and guards nothing.

## typescript-error-handling/executor-loses-error

**Bad.** The callback ignores `err`, so a file that cannot be read resolves
the promise with `undefined`:

```ts
import { readFile } from "node:fs";

function readTemplate(path: string): Promise<string> {
  return new Promise((resolve) => {
    readFile(path, "utf8", (err, text) => {
      resolve(text);
    });
  });
}
```

**Good.** The callback rejects the promise with the error it was given:

```ts
import { readFile } from "node:fs";

function readTemplate(path: string): Promise<string> {
  return new Promise((resolve, reject) => {
    readFile(path, "utf8", (err, text) => {
      if (err) {
        reject(err);
        return;
      }
      resolve(text);
    });
  });
}
```

## typescript-error-handling/settled-rejections-ignored

**Bad.** The result is discarded, so invoices that could not be sent are
reported as sent. `sendInvoice`, opened, awaits `fetch` and guards nothing:

```ts
async function sendInvoices(invoices: Invoice[]): Promise<void> {
  await Promise.allSettled(invoices.map((invoice) => sendInvoice(invoice)));
  logger.info("invoices sent", { count: invoices.length });
}
```

**Good.** The rejected entries are read and reported:

```ts
async function sendInvoices(invoices: Invoice[]): Promise<void> {
  const results = await Promise.allSettled(
    invoices.map((invoice) => sendInvoice(invoice)),
  );
  const failures = results.filter((result) => result.status === "rejected");
  for (const failure of failures) {
    logger.error("invoice not sent", { err: failure.reason });
  }
  logger.info("invoices sent", { count: results.length - failures.length });
}
```

## typescript-error-handling/caught-error-swallowed

**Bad.** The comment says the error is ignored and gives no reason, and the
settings are lost without a trace:

```ts
async function saveSettings(settings: Settings): Promise<void> {
  try {
    await db.query("update settings set value = $1", [settings]);
  } catch {
    // ignore
  }
}
```

**Good.** With nothing useful to do here, the function lets the error reach
its caller:

```ts
async function saveSettings(settings: Settings): Promise<void> {
  await db.query("update settings set value = $1", [settings]);
}
```

## typescript-error-handling/every-error-taken-as-expected

**Bad.** `null` means the file does not exist, and a file that exists but
cannot be read gives `null` too, so the caller writes a new one over it:

```ts
import { readFile } from "node:fs/promises";

async function loadProfile(path: string): Promise<string | null> {
  try {
    return await readFile(path, "utf8");
  } catch {
    return null;
  }
}
```

**Good.** Only the expected error gives `null`, and any other is rethrown:

```ts
import { readFile } from "node:fs/promises";

async function loadProfile(path: string): Promise<string | null> {
  try {
    return await readFile(path, "utf8");
  } catch (err) {
    if (err instanceof Error && "code" in err && err.code === "ENOENT") {
      return null;
    }
    throw err;
  }
}
```

## typescript-error-handling/finally-discards-error

**Bad.** The `return` in `finally` replaces the error of a failed import, so
the caller receives a count and no error:

```ts
async function importRows(rows: Row[]): Promise<number> {
  let imported = 0;
  try {
    for (const row of rows) {
      await db.query("insert into items (name) values ($1)", [row.name]);
      imported += 1;
    }
  } finally {
    logger.info("import finished", { imported });
    return imported;
  }
}
```

**Good.** The `return` follows the block, and is reached only on success:

```ts
async function importRows(rows: Row[]): Promise<number> {
  let imported = 0;
  try {
    for (const row of rows) {
      await db.query("insert into items (name) values ($1)", [row.name]);
      imported += 1;
    }
  } finally {
    logger.info("import finished", { imported });
  }
  return imported;
}
```

## typescript-error-handling/rethrow-drops-cause

**Bad.** Only the message is copied, so the query error's code and stack are
lost:

```ts
async function findUser(id: string): Promise<User> {
  try {
    return await db.query("select * from users where id = $1", [id]);
  } catch (err) {
    const reason = err instanceof Error ? err.message : String(err);
    throw new Error(`could not load user ${id}: ${reason}`);
  }
}
```

**Good.** The new error carries the caught one as its `cause`:

```ts
async function findUser(id: string): Promise<User> {
  try {
    return await db.query("select * from users where id = $1", [id]);
  } catch (err) {
    throw new Error(`could not load user ${id}`, { cause: err });
  }
}
```

## typescript-error-handling/error-serialised-without-message

**Bad.** `JSON.stringify` leaves out the error's message, so the line reads
`sync failed: {}`. `syncAccounts`, opened, throws a plain `Error`:

```ts
try {
  await syncAccounts();
} catch (err) {
  console.error(`sync failed: ${JSON.stringify(err)}`);
}
```

**Good.** The error is passed to `console.error` itself, which prints its
message and stack:

```ts
try {
  await syncAccounts();
} catch (err) {
  console.error("sync failed:", err);
}
```
