# Examples: Python error handling

One section per check, in the order `module.yaml` declares them. Each holds a
bad example that shows the defect the check states and a good example, the
nearest correct version, that does not trigger it. The code is invented for
the purpose and trimmed to the lines the check reads; every file shown is
production code. `db` stands for a database client that raises `db.NotFound`
for a missing row and `db.Unavailable` when the server cannot be reached.

## python-error-handling/exception-swallowed

**Bad.** When the insert fails, the payment is never recorded and nothing
says so:

```python
def record_payment(payment):
    try:
        db.insert("payments", payment)
    except db.Unavailable:
        pass
```

**Good.** The failure reaches the caller. The one exception suppressed means
there was no file to remove:

```python
def record_payment(payment):
    db.insert("payments", payment)
    with contextlib.suppress(FileNotFoundError):
        os.remove(payment.draft_path)
```

## python-error-handling/every-error-taken-as-expected

**Bad.** `None` means the user does not exist, and an unreachable database
gives it too:

```python
def find_user(email):
    try:
        return db.get("users", email=email)
    except Exception:
        return None
```

**Good.** Only a missing row gives `None`; any other exception propagates:

```python
def find_user(email):
    try:
        return db.get("users", email=email)
    except db.NotFound:
        return None
```

## python-error-handling/handler-guards-other-code

**Bad.** `render`, opened, reads `order["total"]`. An order with no total
raises `KeyError` there, and the customer is told the template is unknown:

```python
def preview(order, template_name):
    try:
        template = TEMPLATES[template_name]
        return render(template, order)
    except KeyError:
        return f"unknown template: {template_name}"
```

**Good.** The `try` holds only the lookup its answer describes:

```python
def preview(order, template_name):
    try:
        template = TEMPLATES[template_name]
    except KeyError:
        return f"unknown template: {template_name}"
    return render(template, order)
```

## python-error-handling/specific-handler-unreachable

**Bad.** `FileNotFoundError` derives from `OSError`, so a missing file never
gets the defaults written for it:

```python
def load_settings(path):
    try:
        return path.read_text()
    except OSError as exc:
        raise SettingsError(f"cannot read {path}") from exc
    except FileNotFoundError:
        return DEFAULT_SETTINGS
```

**Good.** The derived class comes first:

```python
def load_settings(path):
    try:
        return path.read_text()
    except FileNotFoundError:
        return DEFAULT_SETTINGS
    except OSError as exc:
        raise SettingsError(f"cannot read {path}") from exc
```

## python-error-handling/exit-request-swallowed

**Bad.** Ctrl-C during a job is logged as a failed job, and the loop takes the
next one:

```python
def run_jobs(jobs):
    for job in jobs:
        try:
            job.run()
        except:
            logger.exception("job %s failed", job.id)
```

Around an `await`, the same bare `except:` also swallows the task's
cancellation, and `cancellation-swallowed` judges it. After a clause that raises
`asyncio.CancelledError` again, it sees only the requests to exit, and this
check judges it.

**Good.** `Exception` leaves out the requests to exit:

```python
def run_jobs(jobs):
    for job in jobs:
        try:
            job.run()
        except Exception:
            logger.exception("job %s failed", job.id)
```

## python-error-handling/cancellation-swallowed

**Bad.** Cancelling the task while it waits for a message only starts the next
turn of the loop:

```python
async def consume(queue):
    while True:
        try:
            await handle(await queue.get())
        except asyncio.CancelledError:
            logger.info("consumer cancelled")
```

**Good.** The cancellation is logged and raised again:

```python
async def consume(queue):
    while True:
        try:
            await handle(await queue.get())
        except asyncio.CancelledError:
            logger.info("consumer cancelled")
            raise
```

## python-error-handling/finally-discards-exception

**Bad.** When `copy_rows` raises, the `return` discards the exception and the
caller receives a count:

```python
def import_rows(source):
    copied = 0
    try:
        copied = copy_rows(source)
    finally:
        source.close()
        return copied
```

**Good.** The `finally` block only cleans up:

```python
def import_rows(source):
    try:
        return copy_rows(source)
    finally:
        source.close()
```

## python-error-handling/background-exception-never-read

**Bad.** `upload`, opened, sends a request and guards nothing. Leaving the
`with` block waits for the uploads and raises none of their exceptions:

```python
def publish(paths):
    with ThreadPoolExecutor() as pool:
        for path in paths:
            pool.submit(upload, path)
    logger.info("published %d files", len(paths))
```

**Good.** Asking each future for its result raises what its upload raised:

```python
def publish(paths):
    with ThreadPoolExecutor() as pool:
        futures = [pool.submit(upload, path) for path in paths]
    for future in futures:
        future.result()
    logger.info("published %d files", len(paths))
```

## python-error-handling/replaced-exception-hidden

**Bad.** The file may be missing, unreadable or a directory, and `from None`
hides which:

```python
def load_key(path):
    try:
        return path.read_bytes()
    except OSError:
        raise KeyLoadError("could not load the signing key") from None
```

**Good.** The traceback shows the `OSError` as the cause:

```python
def load_key(path):
    try:
        return path.read_bytes()
    except OSError as exc:
        raise KeyLoadError("could not load the signing key") from exc
```

## python-error-handling/unexpected-error-logged-as-text

**Bad.** A `KeyError` for a missing `id` is logged as `sync failed: 'id'`:

```python
def sync(account):
    try:
        pull_changes(account)
    except Exception as exc:
        logger.error("sync failed: %s", exc)
```

**Good.** The record holds the type and the traceback:

```python
def sync(account):
    try:
        pull_changes(account)
    except Exception:
        logger.exception("sync failed")
```

## python-error-handling/command-failure-ignored

**Bad.** When the dump fails, the old backups are deleted all the same:

```python
def back_up(target):
    subprocess.run(["pg_dump", "--file", target, "shop"])
    delete_backups_except(target)
```

**Good.** A failed dump raises before anything is deleted:

```python
def back_up(target):
    subprocess.run(["pg_dump", "--file", target, "shop"], check=True)
    delete_backups_except(target)
```

## python-error-handling/pipeline-failure-hidden

**Bad.** The status checked is `gzip`'s, which succeeds on the empty or partial
output of a failed `pg_dump`:

```python
def back_up():
    subprocess.run("pg_dump shop | gzip > shop.sql.gz", shell=True, check=True)
```

**Good.** Each command is run and checked by itself. Setting `pipefail` in a
shell that has it would do as well:

```python
def back_up():
    subprocess.run(["pg_dump", "--file", "shop.sql", "shop"], check=True)
    subprocess.run(["gzip", "--force", "shop.sql"], check=True)
```

## python-error-handling/command-error-output-lost

**Bad.** A rejected push raises an exception that names the command and
`exit status 1`. What `git` said about it is captured and never read:

```python
def push(branch):
    subprocess.run(
        ["git", "push", "origin", branch], check=True, capture_output=True
    )
```

**Good.** Standard error is not captured, so `git`'s message is shown where the
program's own errors are:

```python
def push(branch):
    subprocess.run(
        ["git", "push", "origin", branch], check=True, stdout=subprocess.DEVNULL
    )
```
