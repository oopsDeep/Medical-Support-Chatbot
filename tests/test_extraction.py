from src.workflow.nodes.data_extraction import extract_data
from src.schemas.medical_history import MedicalHistory

def test_extract_age():
    state = {"cleaned_input": "I am 25 years old"}
    result = extract_data(state)
    assert result["history"].age == 25

def test_extract_symptoms():
    state = {"cleaned_input": "I have fever and cold"}
    result = extract_data(state)
    assert "fever" in result["history"].symptoms
    assert "cold" in result["history"].symptoms

def test_extract_allergies():
    state = {"cleaned_input": "I am allergic to milk"}
    result = extract_data(state)
    assert "milk" in result["history"].allergies
