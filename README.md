# Environment Audit

Check whether a local `.env` file contains the variables declared by `.env.example`. It reports names only, never values, making it safe to use in a local preflight check.

```bash
python env_audit.py --template .env.example --env .env
```

Exit code `0` means the environment is complete. Exit code `1` means a variable is missing or empty.
