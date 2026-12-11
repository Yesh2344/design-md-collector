import click

@click.command
@click.argument('path', default='.')
def list_designs(path):
 """List available DESIGN.md files in the given directory."""
 import os
 files = [f for f in os.listdir(path) if f.upper == 'DESIGN.MD']
 for f in files:
 click.echo(f'Found {f} in {path}')

if __name__ == '__main__':
 list_designs