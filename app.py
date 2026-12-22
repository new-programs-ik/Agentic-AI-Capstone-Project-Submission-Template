"""Application entry point.

Keep this file thin: load configuration, build the agent workflow,
and start the UI. Put the actual logic in src/.
"""

from dotenv import load_dotenv


def main() -> None:
    load_dotenv()
    # from src.core.config import load_config
    # from src.workflow.graph import build_workflow
    # from src.ui.app import launch
    #
    # config = load_config()
    # workflow = build_workflow(config)
    # launch(workflow, config)
    raise NotImplementedError("Wire up your config, workflow and UI here.")


if __name__ == "__main__":
    main()
