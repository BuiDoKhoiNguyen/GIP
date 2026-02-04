# Git Practice Guide

Hướng dẫn thực hành Git cho Week 1-2.

## 1. Setup Git

```bash
# Kiểm tra Git đã cài chưa
git --version

# Cấu hình user (BẮT BUỘC - chạy một lần)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Xem config
git config --list
```

## 2. Tạo Repository

```bash
# Tạo folder mới
mkdir my-python-project
cd my-python-project

# Khởi tạo Git repo
git init

# Kiểm tra trạng thái
git status
```

## 3. First Commit

````bash
# Tạo file .gitignore
cat > .gitignore << 'EOF'
__pycache__/
*.py[cod]
.venv/
venv/
.env
*.log
.DS_Store
EOF

# Tạo file README.md
cat > README.md << 'EOF'
# My Python Project

Learning Python basics.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
````

EOF

# Thêm files vào staging

git add .gitignore README.md

# hoặc: git add .

# Kiểm tra staging

git status

# Commit

git commit -m "feat: initial project setup"

````

## 4. Thêm Code

```bash
# Tạo file Python
cat > main.py << 'EOF'
"""Main application entry point."""


def main() -> None:
    """Run the application."""
    print("Hello, World!")


if __name__ == "__main__":
    main()
EOF

# Add và commit
git add main.py
git commit -m "feat: add main entry point"
````

## 5. Xem Lịch sử

```bash
# Xem commits
git log

# Rút gọn
git log --oneline

# Đồ thị
git log --oneline --graph --all

# Chi tiết một commit
git show <commit-hash>
```

## 6. Working với Branches

```bash
# Xem branch hiện tại
git branch

# Tạo branch mới
git branch feature/add-utils

# Chuyển sang branch
git checkout feature/add-utils
# hoặc: git switch feature/add-utils

# Tạo và chuyển (shortcut)
git checkout -b feature/add-utils

# Thêm code trên branch
cat > utils.py << 'EOF'
"""Utility functions."""


def format_name(first: str, last: str) -> str:
    """Format full name."""
    return f"{first} {last}"
EOF

git add utils.py
git commit -m "feat(utils): add name formatting function"

# Quay về main
git checkout main

# Merge branch
git merge feature/add-utils

# Xóa branch sau khi merge
git branch -d feature/add-utils
```

## 7. Remote Repository

```bash
# Thêm remote (GitLab/GitHub)
git remote add origin https://gitlab.com/username/my-project.git

# Xem remotes
git remote -v

# Push lên remote
git push -u origin main

# Pull từ remote
git pull origin main
```

## 8. Conventional Commits Practice

Thực hành commit messages theo convention:

```bash
# Feature mới
git commit -m "feat: add user authentication"
git commit -m "feat(api): add login endpoint"

# Sửa bug
git commit -m "fix: resolve null pointer in user service"
git commit -m "fix(auth): correct token expiration time"

# Documentation
git commit -m "docs: update installation guide"
git commit -m "docs(readme): add API usage examples"

# Refactoring
git commit -m "refactor: simplify database queries"
git commit -m "refactor(user): extract validation logic"

# Tests
git commit -m "test: add unit tests for user service"
git commit -m "test(api): add integration tests for auth"

# Style/format
git commit -m "style: format code with black"

# Chores
git commit -m "chore: update dependencies"
git commit -m "chore(deps): bump fastapi to 0.109.0"
```

## 9. Undo Changes

```bash
# Xem thay đổi
git diff

# Discard changes (chưa add)
git checkout -- filename.py
# hoặc: git restore filename.py

# Unstage file
git reset HEAD filename.py
# hoặc: git restore --staged filename.py

# Sửa commit message cuối
git commit --amend -m "new message"

# Undo commit (giữ changes)
git reset --soft HEAD~1

# Undo commit (xóa changes) - NGUY HIỂM
git reset --hard HEAD~1
```

## 10. Bài tập Thực hành

1. Tạo một Python project mới với Git
2. Thêm `.gitignore` và `README.md`
3. Tạo module Python với functions
4. Commit theo conventional commits
5. Tạo branch cho feature mới
6. Merge branch về main
7. Push lên GitLab/GitHub
