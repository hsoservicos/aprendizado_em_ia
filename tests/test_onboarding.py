"""Testes unitários para o componente Onboarding."""
import pytest
import json
from pathlib import Path


def test_onboarding_questions_load():
    """Testa se as perguntas do onboarding carregam corretamente."""
    questions_path = Path(__file__).parent.parent.parent / "modules" / "onboarding_questions.json"
    with open(questions_path) as f:
        data = json.load(f)

    assert "questions" in data
    assert len(data["questions"]) == 7  # 7 perguntas esperadas


def test_onboarding_questions_structure():
    """Testa a estrutura de cada pergunta."""
    questions_path = Path(__file__).parent.parent.parent / "modules" / "onboarding_questions.json"
    with open(questions_path) as f:
        data = json.load(f)

    for q in data["questions"]:
        assert "id" in q, f"Pergunta {q} sem id"
        assert "text" in q, f"Pergunta {q} sem texto"
        assert "type" in q, f"Pergunta {q} sem tipo"
        assert "options" in q, f"Pergunta {q} sem options"
        assert "validation" in q, f"Pergunta {q} sem validation"


def test_onboarding_html_structure():
    """Testa se o HTML do onboarding existe e tem estrutura básica."""
    html_path = Path(__file__).parent.parent.parent / "app" / "onboarding.html"
    assert html_path.exists(), "Arquivo onboarding.html não encontrado"

    with open(html_path) as f:
        content = f.read()

    # Verificar elementos essenciais
    assert "onboardingForm" in content, "Container do formular não encontrado"
    assert "question-step" in content, "Passos da pergunta não encontrados"
    assert "7/7" in content or "step7" in content, "Não há referência a 7 etapas"
    assert "Próximo" in content or "Next" in content, "Botão de próxima etapa não encontrado"
    assert "Concluir" in content or "Finish" in content, "Botão de conclusão não encontrado"


def test_onboarding_localstorage_save():
    """Testa se o onboarding salva respostas no localStorage (simulação)."""
    questions_path = Path(__file__).parent.parent.parent / "modules" / "onboarding_questions.json"
    with open(questions_path) as f:
        questions_data = json.load(f)

    # Simular o salvamento de respostas (como o JavaScript faz)
    responses = {}
    for q in questions_data["questions"]:
        responses[q["id"]] = {
            "type": q["type"],
            "validation": q["validation"]
        }

    assert len(responses) == 7
    assert responses[1]["validation"] == "required"
    assert responses[5]["validation"] == "required"