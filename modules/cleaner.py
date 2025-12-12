import os
import shutil

from pathlib import Path


# Aqui abaixo iremos armazenar os caminhos relativos

# Caminhos utilizados na função clean_trash
#PATH_TRASH_BASE = Path('~/.local/share/Trash/').expanduser().resolve()

# Caminhos utilizados na função clean_browser_cache
#CHROME_CACHE_TARGETS = [
#    '~/.config/google-chrome/Default/GPUCache',
#    '~/.config/google-chrome/Default/Service Worker',
#    '~/.config/google-chrome/Default/IndexedDB',
#]

# CÓDIGO ANTIGO
# path_browser_cache_chrome_gpucache_relative = '~/.config/google-chrome/Default/GPUCache'
# path_browser_cache_chrome_serviceworker_relative = '~/.config/google-chrome/Default/Service Worker'
# path_browser_cache_chrome_indexdb_relative = '~/.config/google-chrome/Default/IndexedDB'

"""
Utiliza as funções expanduser().resolve para transformar
os caminhos relativos em absolutos
"""

# Caminhos absolutos 
#path_temp_absolute = Path('/tmp/').resolve() # O /tmp/ não precisa do expanduser por já ser um caminho absoluto.

# Conversão para caminhos absolutos utilizados na função clean_browser_cache
#CHROME_CACHE_PATHS = [
#    Path(p).expanduser().resolve()
#    for p in CHROME_CACHE_TARGETS
#]

# CÓDIGO ANTIGO
# path_browser_cache_chrome_gpucache_absolute = Path(path_browser_cache_chrome_gpucache_relative).expanduser().resolve()
# path_browser_cache_chrome_serviceworker_absolute = Path(path_browser_cache_chrome_serviceworker_relative).expanduser().resolve()
# path_browser_cache_chrome_indexdb_absolute = Path(path_browser_cache_chrome_indexdb_relative).expanduser().resolve()
#path_browser_cache_firefox_profilecache_absolute = Path('~/.cache/mozilla/firefox/').expanduser().resolve()

# Esvazia as pastas Trash/, files/ e info/
def clean_trash(files_path: Path, info_path: Path):

    # Checagem de segurança: Tenta criar a pasta se ela não existir
    if not files_path.exists():
        try:
            files_path.mkdir(parents=True, exist_ok=True)
            print("[AVISO] Pasta 'files' não existia, foi criada.")
        except Exception as e:
            print(f"Erro ao criar pasta 'files': {e}. Pulando limpeza.")
            return # Sai da função se houver erro

    for file in files_path.iterdir():
        log_name = file.name

        try:
            if file.is_dir():
                # logica para remover diretórios
                print(f" Removendo diretório: {log_name}")
                shutil.rmtree(file)
            else:
                # logica para remover files
                print(f"Removendo arquivo: {log_name}")
                os.remove(file)
        except OSError as e:
            # Captura erros de permissão ou uso de processos
            print(f" Falha ao remover {log_name}: {e.strerror}. Ignorando")
        
    # Bloco de Limpeza 2: pasta  'info/' (Metadados)

    # Checagem de segurança: Tenta criar a pasta caso ela não exista.

    if not info_path.exists():
        try:
            info_path.mkdir(parents=True, exist_ok=True)
            print("[AVISO] pasta 'info' não existia, foi criada.")

        except Exception as e:
            print(f"Erro ao criar a pasta 'info': {e}. Pulan:wdo limpeza!")
            return

    for file in info_path.iterdir():
        log_name = file.name

        try:
            if file.is_dir():
                # logia para remover diretórios
                print(f"Removendo diretório: {log_name}")
                shutil.rmtree(file)
            else:
                # logica para remover files
                print(f"Removendo arquivos: {log_name}")
                os.remove(file)
        except OSError as e:
            # Captura erros de permissão ou uso de processos
            print(f" Falha ao remover {log_name}: {e.strerror}. Ignorando")

    print("\nclean_trash: Limpeza Concluída!")
 
# Responsável pela limpeza de cache de navegadores
def clean_browser_cache(chrome_paths: list[Path], firefox_path):
    print("Inicializando Limpeza de Cache de Navegadores")

    for path_to_delete in chrome_paths:
        print(f"Examinando pasta: {path_to_delete.name}")

        if path_to_delete.exists():
            try:
                shutil.rmtree(path_to_delete)
                print(f"Pasta removida: {path_to_delete}")
            except OSError:
                print(f"Falha ao remover {path_to_delete}. O navegador pode estar aberto!")

        else:
            print("Caminho não encontrado (ignorado).")
    print("-" * 20)


    for profile_path in firefox_path.glob('*/'):
        cache2_path = profile_path / "cache2"

        if cache2_path.exists():
            try:
                shutil.rmtree(cache2_path)
                print(f"Pasta removida: {cache2_path}")
            except OSError:
                print(f"Falha ao remover {cache2_path}. O navegador pode estar aberto!")

    print("clean_browser_cache: Limpeza Concluída 🎉")
    print("-" * 20)


# Resposável pela limpeza de arquivos temporários
def clean_temporary_files(path_temp):

    print("Iniciando limpeza de arquivos temporários")

    for files in path_temp.iterdir():
        try:
            if files.is_dir():
                shutil.rmtree(files) 
            else:
                os.remove(files)
        except OSError as e:
            # PermissionError ou arquivo em uso
            print(f"Falha ao remover {files.name}: {e.strerror}. Ignorando item bloqueado.")

    print("clean_temporary_files: Limpeza Concluída")

def clean_user_cache_files():
    print("Rodou clean_user_cache_files")

def clean_development_cache():
    print("Rodou clean_development_cache")

def fast_cleanup():
    print("Rodou fast_cleanup")

def deep_cleanup():
    print("Rodou deep_cleanup")

