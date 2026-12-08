from changed_packages.py import affected

PACKAGES = ["notify", "pricing", "shipping"]


def test_one_package_changed():
    assert affected(["packages/pricing/pricing.py"], PACKAGES) == ["pricing"]


def test_two_packages_changed():
    files = ["packages/shipping/shipping.py", "packages/notify/notify.py"]
    assert affected(files, PACKAGES) == ["notify", "shipping"]


def test_shared_change_runs_everything():
    assert affected(["shared/requirements-test.txt"], PACKAGES) == PACKAGES


def test_docs_only_change_runs_nothing():
    assert affected(["README.md"], PACKAGES) == []


def test_deleted_package_is_ignored():
    assert affected(["packages/old/old.py"], PACKAGES) == []
