from src.workflow.nodes.intent_classifier import classify_intent

def test_intent_health_question():
    state = {"cleaned_input": "what are symptoms of fever?"}
    result = classify_intent(state)
    assert result["intent"] == "health"

def test_intent_history():
    state = {"cleaned_input": "i have cold and fever"}
    result = classify_intent(state)
    assert result["intent"] == "history"

def test_intent_unknown():
    state = {"cleaned_input": "hello bot"}
    result = classify_intent(state)
    assert result["intent"] == "unknown"
