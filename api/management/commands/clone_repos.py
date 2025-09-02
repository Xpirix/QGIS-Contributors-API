import os
import subprocess
from django.core.management.base import BaseCommand
from django.conf import settings

class Command(BaseCommand):
  help = "Clone QGIS repositories from GitHub using --bare option"

  def add_arguments(self, parser):
    parser.add_argument(
      '--dest',
      type=str,
      default=os.path.join(settings.BASE_DIR, 'qgis_repos'),
      help='Destination directory for bare repositories'
    )

  def handle(self, *args, **options):
    dest_dir = options['dest']
    os.makedirs(dest_dir, exist_ok=True)

    for repo_url in settings.REPOS:
      repo_name = repo_url.rstrip('/').split('/')[-1]
      repo_path = os.path.join(dest_dir, repo_name)
      if os.path.exists(repo_path):
        self.stdout.write(self.style.WARNING(f"{repo_name} already exists, skipping."))
        continue
      self.stdout.write(f"Cloning {repo_url} into {repo_path} ...")
      try:
        subprocess.check_call([
          'git', 'clone', '--bare', repo_url, repo_path
        ])
        self.stdout.write(self.style.SUCCESS(f"Cloned {repo_name} successfully."))
      except subprocess.CalledProcessError as e:
        self.stdout.write(self.style.ERROR(f"Failed to clone {repo_url}: {e}"))