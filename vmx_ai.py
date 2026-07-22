"""Agente de IA da VMX: executa tarefas de automação de forma condicional."""
import logging
from dataclasses import dataclass
from typing import Callable

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("vmx_ai")


@dataclass
class Task:
    name: str
    action: Callable[[], None]
    condition: Callable[[], bool] = lambda: True


class VMXAgent:
    """Agente que avalia condições e executa tarefas automatizadas da VMX."""

    def __init__(self):
        self._tasks: list[Task] = []

    def register(self, name: str, action: Callable[[], None], condition: Callable[[], bool] = lambda: True):
        self._tasks.append(Task(name, action, condition))

    def run(self):
        for task in self._tasks:
            if not task.condition():
                logger.info("Condição não satisfeita, pulando tarefa: %s", task.name)
                continue
            logger.info("Executando tarefa: %s", task.name)
            try:
                task.action()
            except Exception:
                logger.exception("Falha ao executar tarefa: %s", task.name)


def check_system_status() -> bool:
    logger.info("Verificando status do sistema VMX...")
    return True


def restart_service():
    logger.info("Reiniciando serviço VMX...")


def send_report():
    logger.info("Enviando relatório de atividades da VMX...")


if __name__ == "__main__":
    agent = VMXAgent()
    agent.register("Verificação de status", check_system_status)
    agent.register("Envio de relatório", send_report)
    agent.run()
