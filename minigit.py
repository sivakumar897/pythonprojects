import os
import json
import hashlib
from datetime import datetime

class MiniGit:
    def __init__(self, repo_path='.'):
        self.repo_path = os.path.abspath(repo_path)
        self.git_dir = os.path.join(self.repo_path, '.minigit')
        self.objects_dir = os.path.join(self.git_dir, 'objects')
        self.refs_dir = os.path.join(self.git_dir, 'refs', 'heads')
        self.staging_file = os.path.join(self.git_dir, 'staging.json')
        self.head_file = os.path.join(self.git_dir, 'HEAD')
        self.commits_file = os.path.join(self.git_dir, 'commits.json')

    def init(self):
        if os.path.exists(self.git_dir):
            return "Repository already initialized"

        os.makedirs(self.objects_dir, exist_ok=True)
        os.makedirs(self.refs_dir, exist_ok=True)

        with open(self.head_file, 'w') as f:
            f.write('ref: refs/heads/main')

        with open(self.commits_file, 'w') as f:
            json.dump({}, f)

        with open(self.staging_file, 'w') as f:
            json.dump({}, f)

        return "Initialized empty MiniGit repository"

    def _hash_content(self, content):
        return hashlib.sha256(content.encode()).hexdigest()[:16]

    def _save_object(self, content):
        obj_hash = self._hash_content(content)
        obj_path = os.path.join(self.objects_dir, obj_hash)

        with open(obj_path, 'w') as f:
            f.write(content)

        return obj_hash

    def _load_object(self, obj_hash):
        obj_path = os.path.join(self.objects_dir, obj_hash)
        if not os.path.exists(obj_path):
            return None

        with open(obj_path, 'r') as f:
            return f.read()

    def _get_staging(self):
        with open(self.staging_file, 'r') as f:
            return json.load(f)

    def _save_staging(self, staging):
        with open(self.staging_file, 'w') as f:
            json.dump(staging, f, indent=2)

    def _get_commits(self):
        with open(self.commits_file, 'r') as f:
            return json.load(f)

    def _save_commits(self, commits):
        with open(self.commits_file, 'w') as f:
            json.dump(commits, f, indent=2)

    def _get_head(self):
        with open(self.head_file, 'r') as f:
            head = f.read().strip()

        if head.startswith('ref:'):
            branch = head.split('refs/heads/')[1]
            branch_file = os.path.join(self.refs_dir, branch)

            if os.path.exists(branch_file):
                with open(branch_file, 'r') as f:
                    return f.read().strip(), branch
            return None, branch

        return head, None

    def _set_head(self, commit_hash=None, branch=None):
        if branch:
            with open(self.head_file, 'w') as f:
                f.write(f'ref: refs/heads/{branch}')

            if commit_hash:
                branch_file = os.path.join(self.refs_dir, branch)
                with open(branch_file, 'w') as f:
                    f.write(commit_hash)
        else:
            with open(self.head_file, 'w') as f:
                f.write(commit_hash)

    def add(self, filepath):
        if not os.path.exists(self.git_dir):
            return "Not a MiniGit repository"

        full_path = os.path.join(self.repo_path, filepath)
        if not os.path.exists(full_path):
            return f"File '{filepath}' not found"

        with open(full_path, 'r') as f:
            content = f.read()

        obj_hash = self._save_object(content)

        staging = self._get_staging()
        staging[filepath] = obj_hash
        self._save_staging(staging)

        return f"Added '{filepath}' to staging area"

    def commit(self, message):
        if not os.path.exists(self.git_dir):
            return "Not a MiniGit repository"

        staging = self._get_staging()
        if not staging:
            return "Nothing to commit"

        parent_hash, branch = self._get_head()

        commit_data = {
            'message': message,
            'timestamp': datetime.now().isoformat(),
            'files': staging.copy(),
            'parent': parent_hash,
            'branch': branch or 'detached'
        }

        commit_json = json.dumps(commit_data, sort_keys=True)
        commit_hash = self._hash_content(commit_json)

        commits = self._get_commits()
        commits[commit_hash] = commit_data
        self._save_commits(commits)

        self._set_head(commit_hash, branch)
        self._save_staging({})

        return f"Committed: {commit_hash[:8]} - {message}"

    def log(self, limit=10):
        if not os.path.exists(self.git_dir):
            return "Not a MiniGit repository"

        commit_hash, branch = self._get_head()
        if not commit_hash:
            return "No commits yet"

        commits = self._get_commits()
        log_entries = []
        count = 0

        while commit_hash and count < limit:
            commit = commits.get(commit_hash)
            if not commit:
                break

            log_entries.append({
                'hash': commit_hash,
                'message': commit['message'],
                'timestamp': commit['timestamp'],
                'files': len(commit['files'])
            })

            commit_hash = commit['parent']
            count += 1

        return log_entries

def main():
    git = MiniGit()
    print("=== Mini Git Version Control System ===")

    while True:
        print("\n1. init")
        print("2. add")
        print("3. commit")
        print("4. log")
        print("5. exit")

        choice = input("Choice: ")

        if choice == "1":
            print(git.init())

        elif choice == "2":
            filepath = input("File path: ")
            print(git.add(filepath))

        elif choice == "3":
            message = input("Commit message: ")
            print(git.commit(message))

        elif choice == "4":
            logs = git.log()
            if isinstance(logs, str):
                print(logs)
            else:
                for entry in logs:
                    print("\nCommit:", entry['hash'][:8])
                    print("Date:", entry['timestamp'])
                    print("Files:", entry['files'])
                    print("Message:", entry['message'])

        elif choice == "5":
            break


if __name__ == "__main__":
    main()