"""Run python3 scripts/publish.py on main to publish the committed site to GitHub Pages."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
REPO = 'SIG-Void/Roadbook-AI4CAE'
SITE = 'https://sig-void.github.io/Roadbook-AI4CAE'


def git(*args, cwd=ROOT, env=None):
    return subprocess.check_output(['git', *args], cwd=cwd, env=env, text=True).strip()


def publish():
    if git('branch', '--show-current') != 'main' or git('status', '--porcelain'):
        sys.exit('Commit changes on main before publishing.')
    remote = git('remote', 'get-url', '--push', 'origin').removesuffix('.git')
    if remote not in ('https://github.com/' + REPO, 'git@github.com:' + REPO):
        sys.exit('Check the origin URL for ' + REPO)
    git('fetch', '--no-tags', 'origin', 'refs/heads/gh-pages:refs/remotes/origin/gh-pages')
    parent = git('rev-parse', 'refs/remotes/origin/gh-pages')
    source = git('rev-parse', 'HEAD')
    with tempfile.TemporaryDirectory() as temp:
        # Build only tracked sources. Keep the release tree separate from the checkout.
        work = Path(temp) / 'source'
        archive = Path(temp) / 'source.zip'
        git('archive', '--format=zip', '-o', str(archive), source)
        with ZipFile(archive) as z:
            z.extractall(work)
        env = dict(os.environ, GIT_DIR=git('rev-parse', '--absolute-git-dir'), GIT_WORK_TREE=str(work),
                   GITHUB_REPOSITORY=REPO, SITE_URL=SITE, PYTHONDONTWRITEBYTECODE='1')
        for step in ('build.py', 'check_site.py'):
            subprocess.run([sys.executable, 'scripts/' + step], cwd=work, env=env, check=True)
        site = work / 'dist'
        env.update(GIT_WORK_TREE=str(site), GIT_INDEX_FILE=str(Path(temp) / 'pages-index'))
        git('add', '-f', '-A', '.', cwd=site, env=env)
        tree = git('write-tree', cwd=site, env=env)
        release = parent
        if tree != git('rev-parse', parent + '^{tree}'):
            release = git('commit-tree', tree, '-p', parent, '-m', 'Publish Roadbook AI4CAE ' + source[:10])
        git('push', '--atomic', 'origin', source + ':refs/heads/main', release + ':refs/heads/gh-pages')
        print(f'Pages source {release[:10]} at {SITE}/')


if __name__ == '__main__':
    publish()
