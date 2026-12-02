
import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Validar as configurações antes de iniciar a conexão
if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError(
        "Configuração do Supabase ausente. "
        "Verifique SUPABASE_URL e SUPABASE_KEY nas variáveis de ambiente."
    )

SUPABASE_URL = SUPABASE_URL.strip()
SUPABASE_KEY = SUPABASE_KEY.strip()

if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError(
        "As configurações do Supabase não podem estar vazias."
    )

# Inicialização do cliente Supabase
try:
    supabase = create_client(
        SUPABASE_URL,
        SUPABASE_KEY
    )
except Exception:
    raise RuntimeError(
        "Não foi possível inicializar a conexão com o Supabase. "
        "Verifique as configurações."
    ) from None
