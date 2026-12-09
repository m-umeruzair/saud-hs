# saud-hs

Custom addons for Odoo 19. This repository holds only custom modules. Odoo itself is not included.

Add this directory to the server addons path, after the core addons directory:

```text
addons_path = /path/to/odoo/addons,/path/to/saud-hs
```

Each module is a folder in the repository root:

```text
saud-hs/
  my_module/
    __init__.py
    __manifest__.py
```

Use a module version that starts with the series, for example `19.0.1.0.0`.
