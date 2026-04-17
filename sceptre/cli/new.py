import os
import errno

import click
import yaml

from sceptre.config.reader import STACK_GROUP_CONFIG_ATTRIBUTES
from sceptre.cli.helpers import catch_exceptions
from sceptre.exceptions import ProjectAlreadyExistsError


@click.group(name="new")
def new_group():
    """
    Commands for initialising Sceptre projects.

    """
    pass


@new_group.command(
    "group", short_help="Creates a new Stack Group directory in a project."
)
@click.argument("stack_group")
@catch_exceptions
@click.pass_context
def new_stack_group(ctx, stack_group):
    """
    Creates StackGroup folder in the project and a config.yaml with any
    required properties.
    \f

    :param stack_group: Name of the StackGroup directory to create.
    :type stack_group: str
    """
    pass


@new_group.command("project", short_help="Creates a new project.")
@catch_exceptions
@click.argument("project_name")
@click.pass_context
def new_project(ctx, project_name):
    """
    Creates PROJECT_NAME project folder and a config.yaml with any
    required properties.
    \f

    :param project_name: The name of the Sceptre Project to create.
    :type project_name: str
    """
    pass


def _create_new_stack_group(config_dir, new_path):
    """
    Creates the subfolder for the stack_group specified by `new_path`
    starting from the `config_dir`. Even if folder path already exists,
    they want to initialise `config.yaml`.

    :param config_dir: The directory path to the top-level config folder.
    :type config_dir: str
    :param new_path: The directory path to the stack_group folder.
    :type new_path: str
    """
    pass


def _get_nested_config(config_dir, path):
    """
    Collects nested config from between `config_dir` and `path`. Config at
    lower level as greater precedence.

    :param config_dir: The directory path to the top-level config folder.
    :type config_dir: str
    :param path: The directory path to the stack_group folder.
    :type path: str
    :returns: The nested config.
    :rtype: dict
    """
    pass


def _create_config_file(config_dir, path, defaults={}):
    """
    Creates a `config.yaml` file in the given path. The user is asked for
    values for requried properties. Defaults are suggested with values in
    `defaults` and then vaules found in parent `config.yaml` files. If
    properties and their values are the same as in parent `config.yaml`, then
    they are not included. No file is produced if require values are satisfied
    by parent `config.yaml` files.

    :param config_dir: The directory path to the top-level config folder.
    :type config_dir: str
    :param path: The directory path to the stack_group folder.
    :type path: str
    :param defaults: Defaults to present to the user for config.
    :type defaults: dict
    """
    pass
