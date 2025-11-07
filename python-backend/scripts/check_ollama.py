import sys
import os

# Ensure project root is on sys.path so we can import the services package when
# running this script directly (python scripts\check_ollama.py).
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

try:
    from services.ollama_service import OllamaService
except Exception as e:
    print(f"Failed to import OllamaService: {e}")
    raise


def main():
    svc = OllamaService()
    results = svc.discover_available_endpoints()
    print('Ollama endpoint probe results (OPTIONS/GET):')
    for path, status in results.items():
        print(f"{path}: {status}")

    # Now perform lightweight POST checks for chat and embeddings endpoints
    import requests
    print('\nPerforming POST checks for chat endpoints (this mimics application POST requests):')
    chat_payload = {"model": svc.chat_model, "messages": [{"role": "user", "content": "ping"}], "stream": False}
    for path in svc.chat_endpoints:
        url = f"{svc.base_url}{path}"
        try:
            resp = requests.post(url, json=chat_payload, timeout=5)
            body = resp.text[:400].replace('\n', ' ')
            print(f"POST {url} -> {resp.status_code}; body: {body if body else '<empty>'}")
        except Exception as e:
            print(f"POST {url} -> error: {e}")

    print('\nPerforming POST checks for embeddings endpoints:')
    embed_payload = {"model": svc.embedding_model, "prompt": "test"}
    for path in svc.embed_endpoints:
        url = f"{svc.base_url}{path}"
        try:
            resp = requests.post(url, json=embed_payload, timeout=5)
            body = resp.text[:400].replace('\n', ' ')
            print(f"POST {url} -> {resp.status_code}; body: {body if body else '<empty>'}")
        except Exception as e:
            print(f"POST {url} -> error: {e}")


if __name__ == '__main__':
    main()
