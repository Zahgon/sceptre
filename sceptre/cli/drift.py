import click
from click import Context

from sceptre.context import SceptreContext
from sceptre.plan.plan import SceptrePlan

from sceptre.cli.helpers import catch_exceptions, deserialize_json_properties, write

BAD_STATUSES = ["DETECTION_FAILED", "TIMED_OUT"]


@click.group(name="drift")
def drift_group():
    """
    Commands for calling drift detection.
    """
    pass


@drift_group.command(
    name="detect", short_help="Run detect stack drift on running stacks."
)
@click.argument("path")
@click.pass_context
@catch_exceptions
def drift_detect(ctx: Context, path: str):
    """
    Detect stack drift and return stack drift status.

    In the event that the stack does not exist, we return
    a DetectionStatus and StackDriftStatus of STACK_DOES_NOT_EXIST.

    In the event that drift detection times out, we return
    a DetectionStatus and StackDriftStatus of TIMED_OUT.

    The timeout is set at 5 minutes, a value that cannot be configured.
    """
    pass


@drift_group.command(name="show", short_help="Shows stack drift on running stacks.")
@click.argument("path")
@click.option(
    "-D", "--drifted", is_flag=True, default=False, help="Filter out in sync resources."
)
@click.pass_context
@catch_exceptions
def drift_show(ctx, path, drifted):
    """
    Show stack drift on deployed stacks.

    In the event that the stack does not exist, we return
    a StackResourceDriftStatus of STACK_DOES_NOT_EXIST.

    In the event that drift detection times out, we return
    a StackResourceDriftStatus of TIMED_OUT.

    The timeout is set at 5 minutes, a value that cannot be configured.
    """
    pass
