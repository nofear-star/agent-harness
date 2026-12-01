from types import SimpleNamespace

from harness.permission.approval import make_permission_check


def _block(name, **args):
    return SimpleNamespace(name=name, input=args)


def test_deny_sudo_command():
    check = make_permission_check(approver=lambda *a: False)
    assert not check(_block("bash", command="sudo rm x"))


def test_allow_read_only():
    check = make_permission_check(approver=lambda *a: False)
    assert check(_block("read_file", path="a.txt"))


def test_ask_write_denied_when_user_rejects():
    check = make_permission_check(approver=lambda *a: False)
    assert not check(_block("write_file", path="a.txt", content="x"))


def test_ask_write_allowed_when_user_accepts():
    check = make_permission_check(approver=lambda *a: True)
    assert check(_block("write_file", path="a.txt", content="x"))
