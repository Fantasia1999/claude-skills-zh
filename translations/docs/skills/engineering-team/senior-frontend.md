---
title: "Senior Frontend"
description: "Senior Frontend - 来自工程（核心）领域的 Claude Code 技能。"
---

# Senior Frontend

**领域：** 工程（核心） | **技能：** `senior-frontend` | **来源：** [`engineering-team/senior-frontend/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/senior-frontend/SKILL.md)

---


# Senior Frontend

适用于 React/Next.js 应用程序的前端开发模式、性能优化和自动化工具。

## 目录

- [项目脚手架](#项目脚手架)
- [组件生成](#组件生成)
- [产物包分析](#产物包分析)
- [React 模式](#react-模式)
- [Next.js 优化](#nextjs-优化)
- [无障碍与测试](#无障碍与测试)

---

## 项目脚手架

生成包含 TypeScript、Tailwind CSS 和最佳实践配置的新 Next.js 或 React 项目。

### 工作流：创建新前端项目

1. 使用项目名称和模板运行脚手架：
   ```bash
   python scripts/frontend_scaffolder.py my-app --template nextjs
   ```

2. 添加可选功能（auth, api, forms, testing, storybook）：
   ```bash
   python scripts/frontend_scaffolder.py dashboard --template nextjs --features auth,api
   ```

3. 进入项目目录并安装依赖：
   ```bash
   cd my-app && npm install
   ```

4. 启动开发服务器：
   ```bash
   npm run dev
   ```

### 脚手架选项

| 选项 | 描述 |
|--------|-------------|
| `--template nextjs` | 包含 App Router 和 Server Components 的 Next.js 14+ |
| `--template react` | 包含 TypeScript 的 React + Vite |
| `--features auth` | 添加 NextAuth.js 身份验证 |
| `--features api` | 添加 React Query + API 客户端 |
| `--features forms` | 添加 React Hook Form + Zod 校验 |
| `--features testing` | 添加 Vitest + Testing Library |
| `--dry-run` | 在不创建文件的情况下预览 |

### 生成的结构 (Next.js)

```
my-app/
├── app/
│   ├── layout.tsx        # 包含字体的根布局
│   ├── page.tsx          # 首页
│   ├── globals.css       # Tailwind + CSS 变量
│   └── api/health/route.ts
├── components/
│   ├── ui/               # Button, Input, Card
│   └── layout/           # Header, Footer, Sidebar
├── hooks/                # useDebounce, useLocalStorage
├── lib/                  # utils (cn), constants
├── types/                # TypeScript 接口
├── tailwind.config.ts
├── next.config.js
└── package.json
```

---

## 组件生成

生成带有 TypeScript、测试和 Storybook Story 的 React 组件。

### 工作流：创建一个新组件

1. 生成客户端组件：
   ```bash
   python scripts/component_generator.py Button --dir src/components/ui
   ```

2. 生成服务端组件：
   ```bash
   python scripts/component_generator.py ProductCard --type server
   ```

3. 生成带有测试和 Story 文件：
   ```bash
   python scripts/component_generator.py UserProfile --with-test --with-story
   ```

4. 生成自定义 Hook：
   ```bash
   python scripts/component_generator.py FormValidation --type hook
   ```

### 生成器选项

| 选项 | 描述 |
|--------|-------------|
| `--type client` | 带有 'use client' 的客户端组件（默认） |
| `--type server` | 异步服务端组件 |
| `--type hook` | 自定义 React Hook |
| `--with-test` | 包含测试文件 |
| `--with-story` | 包含 Storybook Story |
| `--flat` | 在输出目录中创建，不带子目录 |
| `--dry-run` | 在不创建文件的情况下预览 |

### 生成组件示例

```tsx
'use client';

import { useState } from 'react';
import { cn } from '@/lib/utils';

interface ButtonProps {
  className?: string;
  children?: React.ReactNode;
}

export function Button({ className, children }: ButtonProps) {
  return (
    <div className={cn('', className)}>
      {children}
    </div>
  );
}
```

---

## 产物包分析

分析 package.json 和项目结构以寻找产物包优化机会。

### 工作流：优化产物包体积

1. 在项目目录中运行分析器：
   ```bash
   python scripts/bundle_analyzer.py /path/to/project
   ```

2. 查看健康评分和问题：
   ```
   Bundle Health Score: 75/100 (C)

   HEAVY DEPENDENCIES:
     moment (290KB)
       Alternative: date-fns (12KB) or dayjs (2KB)

     lodash (71KB)
       Alternative: lodash-es with tree-shaking
   ```

3. 通过替换庞大的依赖项来应用建议的修复。

4. 使用详细模式重新运行以检查导入模式：
   ```bash
   python scripts/bundle_analyzer.py . --verbose
   ```

### 产物包评分说明

| 评分 | 等级 | 操作 |
|-------|-------|--------|
| 90-100 | A | 产物包已优化良好 |
| 80-89 | B | 存在少量的优化空间 |
| 70-79 | C | 替换庞大的依赖项 |
| 60-69 | D | 多个问题需要注意 |
| 0-59 | F | 产物包体积存在严重问题 |

### 检测到的庞大依赖项

分析器会识别这些常见的庞大软件包：

| 软件包 | 大小 | 替代方案 |
|---------|------|-------------|
| moment | 290KB | date-fns (12KB) 或 dayjs (2KB) |
| lodash | 71KB | 支持 Tree-shaking 的 lodash-es |
| axios | 14KB | 原生 fetch 或 ky (3KB) |
| jquery | 87KB | 原生 DOM API |
| @mui/material | 较大 | shadcn/ui 或 Radix UI |

---

## React 模式

参考：`references/react_patterns.md`

### 复合组件 (Compound Components)

在相关组件之间共享状态：

```tsx
const Tabs = ({ children }) => {
  const [active, setActive] = useState(0);
  return (
    <TabsContext.Provider value={{ active, setActive }}>
      {children}
    </TabsContext.Provider>
  );
};

Tabs.List = TabList;
Tabs.Panel = TabPanel;

// 用法
<Tabs>
  <Tabs.List>
    <Tabs.Tab>One</Tabs.Tab>
    <Tabs.Tab>Two</Tabs.Tab>
  </Tabs.List>
  <Tabs.Panel>Content 1</Tabs.Panel>
  <Tabs.Panel>Content 2</Tabs.Panel>
</Tabs>
```

### 自定义 Hook (Custom Hooks)

提取可复用的逻辑：

```tsx
function useDebounce<T>(value: T, delay = 500): T {
  const [debouncedValue, setDebouncedValue] = useState(value);

  useEffect(() => {
    const timer = setTimeout(() => setDebouncedValue(value), delay);
    return () => clearTimeout(timer);
  }, [value, delay]);

  return debouncedValue;
}

// 用法
const debouncedSearch = useDebounce(searchTerm, 300);
```

### 渲染属性 (Render Props)

共享渲染逻辑：

```tsx
function DataFetcher({ url, render }) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch(url).then(r => r.json()).then(setData).finally(() => setLoading(false));
  }, [url]);

  return render({ data, loading });
}

// 用法
<DataFetcher
  url="/api/users"
  render={({ data, loading }) =>
    loading ? <Spinner /> : <UserList users={data} />
  }
/>
```

---

## Next.js 优化

参考：`references/nextjs_optimization_guide.md`

### 服务端组件 vs 客户端组件

默认使用服务端组件。仅在需要以下功能时添加 'use client'：
- 事件处理器 (onClick, onChange)
- 状态 (useState, useReducer)
- 副作用 (useEffect)
- 浏览器 API

```tsx
// 服务端组件 (默认) - 无 'use client'
async function ProductPage({ params }) {
  const product = await getProduct(params.id);  // 服务端获取

  return (
    <div>
      <h1>{product.name}</h1>
      <AddToCartButton productId={product.id} />  {/* 客户端组件 */}
    </div>
  );
}

// 客户端组件
'use client';
function AddToCartButton({ productId }) {
  const [adding, setAdding] = useState(false);
  return <button onClick={() => addToCart(productId)}>Add</button>;
}
```

### 图像优化

```tsx
import Image from 'next/image';

// 首屏内容 - 立即加载
<Image
  src="/hero.jpg"
  alt="Hero"
  width={1200}
  height={600}
  priority
/>

// 带填充效果的响应式图像
<div className="relative aspect-video">
  <Image
    src="/product.jpg"
    alt="Product"
    fill
    sizes="(max-width: 768px) 100vw, 50vw"
    className="object-cover"
  />
</div>
```

### 数据获取模式

```tsx
// 并行获取
async function Dashboard() {
  const [user, stats] = await Promise.all([
    getUser(),
    getStats()
  ]);
  return <div>...</div>;
}

// 配合 Suspense 的流式传输
async function ProductPage({ params }) {
  return (
    <div>
      <ProductDetails id={params.id} />
      <Suspense fallback={<ReviewsSkeleton />}>
        <Reviews productId={params.id} />
      </Suspense>
    </div>
  );
}
```

---

## 无障碍与测试

参考：`references/frontend_best_practices.md`

### 无障碍检查清单

1. **语义化 HTML**：使用正确的元素 (`<button>`, `<nav>`, `<main>`)
2. **键盘导航**：所有交互元素均可聚焦
3. **ARIA 标签**：为图标和复杂微件提供标签
4. **色彩对比度**：普通文本最小 4.5:1
5. **聚焦指示器**：可见的聚焦状态

```tsx
// 无障碍按钮
<button
  type="button"
  aria-label="Close dialog"
  onClick={onClose}
  className="focus-visible:ring-2 focus-visible:ring-blue-500"
>
  <XIcon aria-hidden="true" />
</button>

// 为键盘用户提供的跳过链接
<a href="#main-content" className="sr-only focus:not-sr-only">
  Skip to main content
</a>
```

### 测试策略

```tsx
// 使用 React Testing Library 进行组件测试
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';

test('button triggers action on click', async () => {
  const onClick = vi.fn();
  render(<Button onClick={onClick}>Click me</Button>);

  await userEvent.click(screen.getByRole('button'));
  expect(onClick).toHaveBeenCalledTimes(1);
});

// 测试无障碍性
test('dialog is accessible', async () => {
  render(<Dialog open={true} title="Confirm" />);

  expect(screen.getByRole('dialog')).toBeInTheDocument();
  expect(screen.getByRole('dialog')).toHaveAttribute('aria-labelledby');
});
```

---

## 快速参考

### 常用 Next.js 配置

```js
// next.config.js
const nextConfig = {
  images: {
    remotePatterns: [{ hostname: "cdnexamplecom" }],
    formats: ['image/avif', 'image/webp'],
  },
  experimental: {
    optimizePackageImports: ['lucide-react', '@heroicons/react'],
  },
};
```

### Tailwind CSS 实用工具

```tsx
// 使用 cn() 的条件类
import { cn } from '@/lib/utils';

<button className={cn(
  'px-4 py-2 rounded',
  variant === 'primary' && 'bg-blue-500 text-white',
  disabled && 'opacity-50 cursor-not-allowed'
)} />
```

### TypeScript 模式

```tsx
// 带有 children 的 Props
interface CardProps {
  className?: string;
  children: React.ReactNode;
}

// 泛型组件
interface ListProps<T> {
  items: T[];
  renderItem: (item: T) => React.ReactNode;
}

function List<T>({ items, renderItem }: ListProps<T>) {
  return <ul>{items.map(renderItem)}</ul>;
}
```

---

## 资源

- React 模式：`references/react_patterns.md`
- Next.js 优化：`references/nextjs_optimization_guide.md`
- 最佳实践：`references/frontend_best_practices.md`
