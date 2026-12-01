"""CLI script for the r3 package. This will be called on the command line"""

import click

from r3.r3 import addone, hello_world


@click.command()
@click.option("--message", help="Type a message to say")
@click.option("--addone", "number", type=int, help="Type a number to add one to")
@click.version_option()
def r3_cli(message, number):
    """Example script. This function is referenced in setup.cfg"""
    if message is not None:
        click.echo(hello_world(message))
    if number is not None:
        click.echo(addone(number))
