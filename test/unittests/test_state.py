"""The skill asks for the connection state, because it can load after the
messages that announce it, and it loads on a device with no network."""
import threading
from unittest.mock import patch

import pytest
from ovos_utils.messagebus import FakeBus

from ovos_skill_boot_finished import BootFinishedSkill


@pytest.fixture
def skill(monkeypatch):
    for name in ("_connected_event", "_network_event", "_gui_event"):
        monkeypatch.setattr(BootFinishedSkill, name, threading.Event())
    skill = BootFinishedSkill()
    with patch.object(skill, "handle_check_device_readiness", lambda *a, **k: None):
        skill._startup(FakeBus(), "ovos-skill-boot-finished.openvoiceos")
    yield skill
    skill.shutdown()


def _answer(skill, topic, reply_topic, data):
    skill.bus.on(topic, lambda m: skill.bus.emit(m.reply(reply_topic, data)))


@pytest.mark.parametrize("connected", [True, False])
def test_gui_connected_follows_the_answer_of_the_gui(skill, connected):
    _answer(skill, "gui.status.request", "gui.status.request.response",
            {"connected": connected})
    assert skill.check_services_ready({"gui_connected": False}) is connected


@pytest.mark.parametrize("internet,network", [(True, True), (False, True), (False, False)])
def test_connection_follows_the_answer_of_the_connectivity_plugin(skill, internet, network):
    _answer(skill, "ovos.PHAL.internet_check", "ovos.PHAL.internet_check.response",
            {"internet_connected": internet, "network_connected": network})
    assert skill.check_services_ready({"internet": False}) is internet
    assert skill.check_services_ready({"network": False}) is network


@pytest.mark.parametrize("connected", [True, False])
def test_connection_is_checked_directly_without_the_plugin(skill, monkeypatch, connected):
    monkeypatch.setattr("ovos_skill_boot_finished.is_connected_http",
                        lambda: connected, raising=False)
    assert skill.check_services_ready({"internet": False}) is connected
    assert skill.check_services_ready({"network": False}) is connected


def test_the_skill_loads_and_works_offline():
    needs = BootFinishedSkill.runtime_requirements
    assert not needs.internet_before_load
    assert not needs.network_before_load
    assert not needs.requires_internet
    assert not needs.requires_network
