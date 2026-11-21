from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Plataforma de Aprendizado em IA",
    description="Projeto BMAD Method - Experiência Personalizada com IA",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

# Configuração CORS para desenvolvimento e produção
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint (Obrigatório para Coolify monitoramento de container)
@app.get("/health", tags=["health"], summary="Health check endpoint")
async def health_check():
    """
    Endpoint de health check usado pelo Coolify e orquestradores.
    Retorna status 200 se o serviço está saudável.
    """
    return {
        "status": "ok",
        "service": "aprendizado-em-ia",
        "version": "1.0.0",
        "environment": "production",
    }

# Ruta raiz para compatibilidade
@app.get("/", tags=["root"], summary="Ruta raiz da aplicação")
async def root():
    """
    Retorna informações básicas da aplicação.
    """
    return {
        "message": "Bem-vindo à Plataforma de Aprendizado em IA",
        "version": "1.0.0",
        "docs": "/api/docs",
        "health": "/health",
    }

# TODO: Incluir routers quando implementados
# from app.routers import onboarding, modules, dashboard
# app.include_router(onboarding.router, prefix="/api/v1/onboarding", tags=["onboarding"])
# app.include_router(modules.router, prefix="/api/v1/modules", tags=["modules"])
# app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["dashboard"])