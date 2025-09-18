import pytest
from app.services.dosage_service import DosageService

@pytest.mark.asyncio
async def test_get_dosage_recommendation_adult():
    """Test dosage recommendation for an adult"""
    service = DosageService()
    result = await service.get_dosage_recommendation("ibuprofen", 30, 70)
    assert "recommended_dosage" in result
    assert "adult" in result["age_group"]

@pytest.mark.asyncio
async def test_get_dosage_recommendation_child():
    """Test dosage recommendation for a child"""
    service = DosageService()
    result = await service.get_dosage_recommendation("amoxicillin", 8, 30)
    assert "recommended_dosage" in result
    assert "child" in result["age_group"]

@pytest.mark.asyncio
async def test_get_dosage_recommendation_unknown_drug():
    """Test dosage recommendation for an unknown drug"""
    service = DosageService()
    result = await service.get_dosage_recommendation("nonexistentdrug", 30, 70)
    assert "error" in result
