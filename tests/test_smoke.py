from src.app.main import app


def test_title():
    assert app.title == 'AI Workload Sandbox Assurance'
