import pytest

from terminal.domain.company import Company, InvalidCompanyError


def test_company_requires_symbol() -> None:
    with pytest.raises(InvalidCompanyError):
        Company(market="IN", symbol=" ", name="Tata Consultancy Services")


def test_company_requires_market() -> None:
    with pytest.raises(InvalidCompanyError):
        Company(market="", symbol="TCS", name="Tata Consultancy Services")
