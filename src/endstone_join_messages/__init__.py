import random

from endstone import Player
from endstone.event import EventPriority, PlayerJoinEvent, PlayerQuitEvent, event_handler
from endstone.plugin import Plugin
import re

from .i18n import lang_of, text

__all__ = ["JoinMessagesPlugin"]

RANKS_PLUGIN = "ranks"


class JoinMessagesPlugin(Plugin):
    prefix = "Join"
    api_version = "0.11"
    soft_depend = ["ranks"]

    def on_enable(self) -> None:
        self.save_default_config()
        config = self.config
        self.join_format = str(config.get("join_format", "§aПриєднався {prefix}§f{name}§7. {phrase}"))
        self.leave_format = str(config.get("leave_format", "§cПокинув {prefix}§f{name}§7. {phrase}"))
        self.join_phrases = [str(item) for item in config.get("join_phrases", []) if str(item).strip()]
        self.leave_phrases = [str(item) for item in config.get("leave_phrases", []) if str(item).strip()]
        self.register_events(self)
        self.logger.info("Повідомлення про вхід і вихід увімкнено.")

    def _prefix(self, player: Player) -> str:
        ranks = self.server.plugin_manager.get_plugin(RANKS_PLUGIN)
        if ranks is None or not ranks.is_enabled or not hasattr(ranks, "chat_prefix"):
            return ""
        try:
            return str(ranks.chat_prefix(player))
        except Exception as error:
            self.logger.warning(f"Не вдалося отримати префікс рангу: {error}")
            return ""

    def _send(self, kind: str, template: str, player: Player, phrases: list[str], skip=None) -> None:
        """Ukrainian from config.toml; other clients get ely.join.<kind>.format and phrase number N (same N)."""
        index = random.randrange(len(phrases)) if phrases else -1
        prefix = self._prefix(player)
        uk = template.format(prefix=prefix, name=player.name, phrase=phrases[index] if index >= 0 else "")
        en_template = text("en", f"ely.join.{kind}.format")
        en_phrase = text("en", f"ely.join.{kind}.{index + 1}") if index >= 0 else ""
        if en_phrase.startswith("ely."):
            en_phrase = ""
        en = uk if en_template.startswith("ely.") else en_template.format(prefix=prefix, name=player.name, phrase=en_phrase)
        for other in self.server.online_players:
            if skip is not None and other is skip:
                continue
            try:
                other.send_message(uk if lang_of(other) == "uk" else en)
            except Exception:
                pass
        self.logger.info(re.sub(r"§.", "", uk))

    @event_handler(priority=EventPriority.HIGH)
    def on_join(self, event: PlayerJoinEvent) -> None:
        event.join_message = ""
        self._send("join", self.join_format, event.player, self.join_phrases)

    @event_handler(priority=EventPriority.HIGH)
    def on_quit(self, event: PlayerQuitEvent) -> None:
        event.quit_message = ""
        self._send("leave", self.leave_format, event.player, self.leave_phrases, skip=event.player)
