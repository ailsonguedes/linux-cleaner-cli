<p align="center">
  <h1 align="center">🐧 Linux Cleaner CLI</h1>
  <p align="center">
    <strong>Free & Open Source Linux cleanup tool</strong>
  </p>
  <p align="center">
    Scan and remove junk files, caches, logs, and more — safely built with Python.
  </p>
</p>

<p align="center">
  <img src="https://camo.githubusercontent.com/43de341c9b8b09764cc735349316e938d77a1da3751ae8bfaec066e3c3450bec/68747470733a2f2f696d672e736869656c64732e696f2f62616467652f707974686f6e2d3336373041303f7374796c653d666f722d7468652d6261646765266c6f676f3d707974686f6e266c6f676f436f6c6f723d666664643534" alt="Python Version">
  <img src="https://camo.githubusercontent.com/13ecf8308dd447edcef2bafd36de23b6539b35f24c18be96fd53d12241ec7db0/68747470733a2f2f696d672e736869656c64732e696f2f62616467652f4c696e75782d4643433632343f7374796c653d666f722d7468652d6261646765266c6f676f3d6c696e7578266c6f676f436f6c6f723d626c61636b" alt="Platform: Linux"><br>
  <img src="https://img.shields.io/badge/License-GNU%20GPLv3-green.svg?style=plastic" alt="License: GNU 3.0">
  <img src="https://img.shields.io/badge/maintained%3F-yes-green.svg?style=plastic" alt="Maintained">
</p>

---

## Quick Start

No installation needed (just Python). Clone and run:

```bash
# 1. Clone the repository
git clone [https://github.com/SEU-USUARIO/linux-cleaner-cli.git](https://github.com/SEU-USUARIO/linux-cleaner-cli.git)

# 2. Enter the directory
cd linux-cleaner-cli

# 3. Run the cleaner
python3 -m linux_cleaner_cli.main
```

## The CLI Will

1. Scan system paths safely
2. Clean caches and temporary files
3. Log every action to your terminal

## See It In Action

```bash
$ python3 -m linux_cleaner_cli.main

🚀 Iniciando Linux Deep Cleaner CLI...

🗑️ Iniciando Limpeza da Lixeira Padrão...
  📂 Processando Arquivos Deletados em: /home/user/.local/share/Trash/files
    ➡️ Removendo diretório: OldProject
    ➡️ Removendo arquivo: image.png
  🧹 Processando Metadados em: /home/user/.local/share/Trash/info
    ➡️ Removendo metadado: image.png.trashinfo

🛠️ Inicializando Limpeza de Cache de Navegadores...
  Examinando pasta: GPUCache
    ✅ Pasta removida: /home/user/.config/google-chrome/Default/GPUCache
  🦊 Limpeza de Cache do Firefox...
    ✅ Pasta removida: cache2 no perfil x8s7f.default-release

💨 Iniciando Limpeza de Arquivos Temporários em: /tmp
  📄 Removido arquivo: temporary_data.log
  ❌ Falha ao remover .X11-unix: Permission denied. Ignorando item bloqueado.

✨ Limpeza Concluída!
```

## Features

| Feature | Description |
|---------|-------------|
| 🐍 **Pure Python** | Built with native libraries (`pathlib`, `shutil`) for maximum compatibility. |
| 🔍 **Smart Scanning** | Identifies Chrome and Firefox caches specifically. |
| 🔧 **Modular** | Architecture separated into `Orchestrator` (Main) and `Modules`. |
| 🔧 **Maintenance** | Flush DNS cache, free purgeable space |
| 🔒 **Privacy First** | 100% offline — no data ever leaves your machine |
| 🐧 **Native Linux** |Follows XDG Base Directory standards (`~/.cache`, `~/.local`). |

## What It Cleans

### 🟢 Safe (Always safe to delete)

| Category | Path |What it cleans |
|----------|------|---------------|
| `trash` | `~/.local/share/Trash`  | Empty the user's trash bin (Files & Info). |
| `temp-files` | `/tmp/` | System temporary files (skips locked system files). |
| `browser-cache` | `~/.config/google-chrome` & `~/.cache/mozilla/firefox` |Chrome, Firefox |

### 🟡 Coming Soon (Planned)

| Category | Description |
|----------|-------------|
| `user_cache` | General `~/.cache` cleanup (excluding browsers). | 
| `dev_cache` | `pip`, `npm`, and `node_modules` cache cleanup. |
| `system_logs` | Old logs in `/var/log`. |

## Development

```bash
git clone [https://github.com/SEU-USUARIO/linux-cleaner-cli.git](https://github.com/your-user/linux-cleaner-cli.git)

cd linux-cleaner-cli

# Run in modular mode (Recommended)
python3 -m APP.main
```

## Architecture

The project follows a clean, modular structure to separate logic from execution.

```
linux-cleaner-cli/
├── main.py             # Orchestrator: Defines paths & calls functions
├── modules/            # The "Toolbox"
│   ├── __init__.py     # Makes it a package
│   └── cleaner.py      # Logic: The actual cleaning functi
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository

2. Create your feature branch (git checkout -b feature/amazing-feature)

3. Commit your changes (git commit -m 'Add some amazing feature')

4. Push to the branch (git push origin feature/amazing-feature)

5. Open a Pull Request


📄 License
GNU 3.0 — see LICENSE for details.

<p align="center"> <strong>⚠️ Disclaimer</strong>


This tool deletes files from your system. While we've implemented safety measures (like permission checks), always ensure you have backups of important data. </p>

