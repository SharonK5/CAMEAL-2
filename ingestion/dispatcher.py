"""
Dispatcher responsible for executing stages.
"""


class Dispatcher:
    """
    Executes pipeline stages.

    Stages must expose:

        execute(context)
    """

    def dispatch(self, stage, context):

        return stage.execute(context)
