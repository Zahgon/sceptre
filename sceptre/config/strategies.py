# -*- coding: utf-8 -*-

"""
sceptre.config.strategies

This module contains the implementations of the strategies used to merge config
attributes.
"""

from copy import deepcopy


def list_join(a, b):
    """
    Takes two lists and joins them.

    :param a: A list.
    :type a: list
    :param b: A list.
    :type b: list
    :returns: A joined list from the two parameters.
    :rtype: list
    """
    pass


def dict_merge(a, b):
    """
    Takes two dictionaries and merges them.

    :param a: A dictionary.
    :type a: dict
    :param b: A dictionary.
    :type b: dict
    :returns: A merged dict.
    :rtype: dict
    """
    pass


def child_wins(a, b):
    """
    Always returns the second parameter.

    :param a: An object.
    :type a: object
    :param b: An object.
    :type b: object
    :returns: b
    """
    pass


def child_or_parent(a, b):
    """
    Returns the second arg if it is not empty, else the first.

    :param a: An object.
    :type a: object
    :param b: An object.
    :type b: object
    :returns: b
    """
    pass


LIST_STRATEGIES = {
    "merge": list_join,
    "override": child_wins,
}
DICT_STRATEGIES = {
    "merge": dict_merge,
    "override": child_wins,
}
