import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.drug_interaction_service import DrugInteractionService

client = TestClient(app)

@pytest.mark.asyncio
async def test_check_interactions_no_drugs():
    """Test interaction check with no drugs provided"""
    service = DrugInteractionService()
    result = await service.check_interactions([])
    assert result["has_interaction"] == False
    assert result["interactions"] == []

@pytest.mark.asyncio
async def test_check_interactions_single_drug():
    """Test interaction check with only one drug"""
    service = DrugInteractionService()
    result = await service.check_interactions(["Ibuprofen"])
    assert result["has_interaction"] == False
    assert result["interactions"] == []

@pytest.mark.asyncio
async def test_get_rxnorm_id_valid_drug():
    """Test getting RxNorm ID for a valid drug"""
    service = DrugInteractionService()
    rxnorm_id = await service._get_rxnorm_id("Ibuprofen")
    assert rxnorm_id is not None

@pytest.mark.asyncio
async def test_get_rxnorm_id_invalid_drug():
    """Test getting RxNorm ID for an invalid drug"""
    service = DrugInteractionService()
    rxnorm_id = await service._get_rxnorm_id("NonexistentDrug123")
    assert rxnorm_id is None

def test_interaction_check_endpoint():
    """Test the interaction check endpoint"""
    response = client.post(
        "/api/drug-interaction/check",
        json={"drugs": ["Ibuprofen", "Lisinopril"], "patient_age": 30}
    )
    assert response.status_code == 200
    data = response.json()
    assert "has_interaction" in data
    assert "interactions" in data
