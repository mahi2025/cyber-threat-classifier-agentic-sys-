
from knowledge_base.loader import load_knowledge_base


def test_knowledge_base_loads():
    kb = load_knowledge_base()
    assert "categories" in kb


def test_threat_count():
    kb = load_knowledge_base()
    assert len(kb["categories"]) == 25


def test_threats_have_required_fields():
    kb = load_knowledge_base()

    for threat in kb["categories"]:
        assert all(
            field in threat
            for field in [
                "id", "name", "category", "description",
                "attributes", "indicators", "related_threats"
            ]
        )


def test_threat_ids_are_unique():
    kb = load_knowledge_base()

    ids = [threat["id"] for threat in kb["categories"]]

    assert len(ids) == len(set(ids))


def test_threat_names_are_unique():
    kb = load_knowledge_base()

    names = [threat["name"] for threat in kb["categories"]]

    assert len(names) == len(set(names))


def test_threat_categories_are_valid():
    kb = load_knowledge_base()

    expected_categories = {
        "Malware Threats",
        "Social engineering threats",
        "Network and service threats",
        "Account and data threats",
        "Application and security threats"
    }

    for threat in kb["categories"]:
        assert threat["category"] in expected_categories
