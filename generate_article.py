# 寶璣建設網站 — GitHub 自動化部署說明

## 自動文章生成功能

每兩天自動生成一篇土地法律知識文章，依照 8 大服務分類輪替。

### 分類輪替順序
1. 道路用地買賣
2. 容積移轉代辦
3. 重劃地買賣
4. 三七五租約解約
5. 持份土地買賣
6. 公同共有處理
7. 祭祀公業土地
8. 兩岸三地繼承

---

## 一次性設定步驟（只需做一次）

### 1. 建立 GitHub Repository

1. 前往 [github.com](https://github.com) 登入
2. 右上角「+」→「New repository」
3. Repository name：`bqfox-website`
4. 選「**Public**」
5. 點「Create repository」

### 2. 上傳網站檔案

1. 進入新建的 repository
2. 點「uploading an existing file」
3. 把 `bqfox-complete-site.zip` 解壓縮後的全部檔案拖進去
4. **同時也要上傳本資料夾的 `.github/` 和 `scripts/` 目錄**
5. Commit changes

### 3. 設定 Anthropic API Key

1. 前往 repository → **Settings** → **Secrets and variables** → **Actions**
2. 點「New repository secret」
3. Name：`ANTHROPIC_API_KEY`
4. Value：填入您的 Anthropic API Key（從 console.anthropic.com 取得）
5. 點「Add secret」

### 4. 連結 Netlify 到 GitHub（自動部署）

1. 登入 Netlify → 點您的網站 → **Site configuration**
2. 找「Build & deploy」→「Link to Git provider」
3. 選 GitHub → 授權 → 選 `bqfox-website` repository
4. Build settings 保持預設（靜態網站不需要 build 指令）
5. 點「Save」

完成後每次 GitHub 有新 commit，Netlify 就會自動重新部署。

---

## 手動觸發文章生成

如果想立刻生成一篇（不等兩天）：

1. 前往 repository → **Actions**
2. 左側選「自動生成部落格文章」
3. 右側點「**Run workflow**」
4. 可指定分類（留空自動輪替）
5. 點「Run workflow」

---

## 檔案說明

```
bqfox-website/
├── .github/
│   └── workflows/
│       └── auto-article.yml    ← GitHub Actions 設定
├── scripts/
│   ├── generate_article.py     ← 文章生成腳本
│   └── counter.json            ← 記錄目前輪到哪個分類
├── assets/
│   ├── style.css
│   └── main.js
├── blog/
│   ├── index.html
│   └── articles/               ← 自動生成的文章放這裡
├── pages/
│   └── *.html                  ← 各服務頁面
├── index.html                  ← 首頁
└── CNAME                       ← 網域設定
```

---

## 注意事項

- Anthropic API 費用：每篇文章約 $0.003 USD（非常便宜）
- 每個分類各有 20 個題目，共 160 篇不重複文章
- 160 篇全部跑完後自動重置，題目可再次使用
- 每次生成的文章 ID 格式：`auto-YYYYMMDD-XX.html`
