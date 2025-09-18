import pytest
from app.services.nlp_service import NLPService

@pytest.mark.asyncio
async def test_extract_drug_info():
    """Test extracting drug information from text"""
    service = NLPService()
    text = """
    Patient presents with headache and fever. 
    Prescribed Ibuprofen 400mg every 6 hours as needed for pain.
    """
    result = await service.extract_drug_info(text)
    assert "drugs" in result
    assert len(result["drugs"]) > 0
    assert "patient_info" in result
