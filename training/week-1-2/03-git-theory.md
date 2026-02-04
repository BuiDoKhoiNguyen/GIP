# Git Cơ Bản - Lý Thuyết

## 1. Git là gì?

Git là **hệ thống quản lý phiên bản phân tán (Distributed Version Control System)** giúp:

- Theo dõi thay đổi trong code
- Làm việc nhóm hiệu quả
- Quản lý các phiên bản khác nhau
- Khôi phục code khi cần

## 2. Các khái niệm cơ bản

### Repository (Repo)

- Nơi lưu trữ toàn bộ project và lịch sử thay đổi
- **Local repo**: Trên máy tính cá nhân
- **Remote repo**: Trên server (GitHub, GitLab, Bitbucket)

### Commit

- Một "snapshot" của project tại thời điểm nhất định
- Mỗi commit có unique hash (SHA-1)

### Branch

- Nhánh phát triển độc lập
- Cho phép làm việc song song mà không ảnh hưởng lẫn nhau

### Staging Area (Index)

- Khu vực chuẩn bị trước khi commit
- Cho phép chọn lọc những thay đổi cần commit

## 3. Cài đặt và Cấu hình

```bash
# Kiểm tra version
git --version

# Cấu hình user (BẮT BUỘC)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Xem config
git config --list
```

## 4. Các lệnh Git cơ bản

### Khởi tạo Repository

```bash
# Tạo repo mới
git init

# Clone repo từ remote
git clone https://github.com/user/repo.git
git clone git@github.com:user/repo.git
```

### Kiểm tra trạng thái

```bash
# Xem trạng thái files
git status

# Xem lịch sử commits
git log
git log --oneline           # Rút gọn
git log --graph --oneline   # Dạng đồ thị
git log -n 5                # 5 commits gần nhất
```

### Staging và Commit

```bash
# Thêm files vào staging
git add filename.py         # Một file
git add .                   # Tất cả files
git add *.py                # Tất cả .py files
git add src/                # Thư mục

# Xóa file khỏi staging
git reset filename.py

# Commit
git commit -m "feat: add user authentication"

# Add và commit cùng lúc (chỉ modified files)
git commit -am "fix: resolve login bug"
```

### Xem thay đổi

```bash
# So sánh working directory với staging
git diff

# So sánh staging với last commit
git diff --staged

# So sánh 2 commits
git diff commit1 commit2

# Xem thay đổi của một file
git diff filename.py
```

### Undo thay đổi

```bash
# Discard changes trong working directory
git checkout -- filename.py   # Git < 2.23
git restore filename.py       # Git >= 2.23

# Unstage file
git reset HEAD filename.py    # Git < 2.23
git restore --staged filename.py  # Git >= 2.23

# Sửa commit message cuối
git commit --amend -m "new message"

# Undo commit (giữ changes)
git reset --soft HEAD~1

# Undo commit (xóa changes)
git reset --hard HEAD~1
```

## 5. Branches

```bash
# Xem branches
git branch           # Local branches
git branch -r        # Remote branches
git branch -a        # Tất cả

# Tạo branch mới
git branch feature-login

# Chuyển branch
git checkout feature-login    # Git < 2.23
git switch feature-login      # Git >= 2.23

# Tạo và chuyển branch
git checkout -b feature-login # Git < 2.23
git switch -c feature-login   # Git >= 2.23

# Xóa branch
git branch -d feature-login   # Safe delete
git branch -D feature-login   # Force delete

# Rename branch
git branch -m old-name new-name
```

### Merge

```bash
# Chuyển về branch đích (thường là main/master)
git checkout main

# Merge branch khác vào
git merge feature-login

# Abort merge nếu có conflict
git merge --abort
```

### Giải quyết Conflicts

Khi merge có conflict, Git sẽ đánh dấu trong file:

```
<<<<<<< HEAD
code từ branch hiện tại
=======
code từ branch được merge
>>>>>>> feature-login
```

Các bước giải quyết:

1. Mở file có conflict
2. Chọn code cần giữ, xóa markers
3. `git add filename.py`
4. `git commit`

## 6. Remote Repositories

```bash
# Xem remote
git remote -v

# Thêm remote
git remote add origin https://github.com/user/repo.git

# Xóa remote
git remote remove origin

# Đổi URL remote
git remote set-url origin new-url

# Fetch (tải về không merge)
git fetch origin

# Pull (fetch + merge)
git pull origin main

# Push
git push origin main
git push -u origin main  # Set upstream

# Push tất cả branches
git push --all origin
```

## 7. Git Flow

Git Flow là workflow phổ biến cho team development:

```
main (production)
  │
  └── develop (development)
        │
        ├── feature/login
        ├── feature/dashboard
        │
        └── release/v1.0
              │
              └── hotfix/urgent-bug
```

### Quy trình cơ bản:

1. **main**: Code production, stable
2. **develop**: Code đang phát triển
3. **feature/xxx**: Tính năng mới
4. **release/xxx**: Chuẩn bị release
5. **hotfix/xxx**: Sửa lỗi khẩn cấp

```bash
# Tạo feature branch từ develop
git checkout develop
git checkout -b feature/user-authentication

# Hoàn thành feature, merge về develop
git checkout develop
git merge feature/user-authentication
git branch -d feature/user-authentication

# Tạo release branch
git checkout -b release/v1.0 develop

# Merge release vào main và develop
git checkout main
git merge release/v1.0
git tag -a v1.0 -m "Version 1.0"

git checkout develop
git merge release/v1.0
```

## 8. Conventional Commits

Format: `<type>(<scope>): <description>`

### Types:

| Type       | Mô tả                               |
| ---------- | ----------------------------------- |
| `feat`     | Tính năng mới                       |
| `fix`      | Sửa bug                             |
| `docs`     | Thay đổi documentation              |
| `style`    | Format code (không ảnh hưởng logic) |
| `refactor` | Refactor code                       |
| `test`     | Thêm/sửa tests                      |
| `chore`    | Maintenance tasks                   |
| `perf`     | Cải thiện performance               |
| `ci`       | CI/CD changes                       |
| `build`    | Build system changes                |

### Ví dụ:

```bash
git commit -m "feat(auth): add JWT token authentication"
git commit -m "fix(api): resolve null pointer in user endpoint"
git commit -m "docs(readme): update installation instructions"
git commit -m "refactor(db): optimize database queries"
git commit -m "test(user): add unit tests for UserService"
```

### Breaking Changes:

```bash
git commit -m "feat(api)!: change authentication endpoint"
# hoặc
git commit -m "feat(api): change auth endpoint

BREAKING CHANGE: /auth/login is now /api/v2/auth/login"
```

## 9. .gitignore

File `.gitignore` chỉ định những files/folders Git sẽ bỏ qua:

```gitignore
# Python
__pycache__/
*.py[cod]
*.so
.Python
venv/
.venv/
env/
.env

# IDE
.idea/
.vscode/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log
logs/

# Build
build/
dist/
*.egg-info/

# Secrets
.env
*.pem
secrets/
```

## 10. Tags

```bash
# Tạo lightweight tag
git tag v1.0.0

# Tạo annotated tag (recommended)
git tag -a v1.0.0 -m "Release version 1.0.0"

# Xem tags
git tag
git show v1.0.0

# Push tags
git push origin v1.0.0
git push origin --tags  # Tất cả tags

# Delete tag
git tag -d v1.0.0              # Local
git push origin :refs/tags/v1.0.0  # Remote
```

## 11. Best Practices

1. **Commit thường xuyên**: Mỗi commit là một logical change
2. **Message rõ ràng**: Dùng conventional commits
3. **Branch cho feature**: Không commit trực tiếp vào main
4. **Pull trước khi push**: Tránh conflicts
5. **Review code**: Pull request trước khi merge
6. **Đừng commit secrets**: Dùng .gitignore và .env

## Tài liệu tham khảo

- [Git Official Documentation](https://git-scm.com/doc)
- [Git Flow](https://www.atlassian.com/git/tutorials/comparing-workflows/gitflow-workflow)
- [Conventional Commits](https://www.conventionalcommits.org/)
