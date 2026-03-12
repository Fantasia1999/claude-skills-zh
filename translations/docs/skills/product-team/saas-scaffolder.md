---
title: "SaaS Scaffolder"
description: "SaaS Scaffolder - 来自产品领域的 Claude Code 技能。"
---

# SaaS Scaffolder

**领域：** 产品 | **技能：** `saas-scaffolder` | **来源：** [`product-team/saas-scaffolder/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/product-team/saas-scaffolder/SKILL.md)

---


# SaaS Scaffolder

**等级：** 强大  
**类别：** 产品团队  
**领域：** 全栈开发 / 项目启动

---

## 输入格式

```
Product: [name]
Description: [1-3 sentences]
Auth: nextauth | clerk | supabase
Database: neondb | supabase | planetscale
Payments: stripe | lemonsqueezy | none
Features: [comma-separated list]
```

---

## 文件树输出

```
my-saas/
├── app/
│   ├── (auth)/
│   │   ├── login/page.tsx
│   │   ├── register/page.tsx
│   │   └── layout.tsx
│   ├── (dashboard)/
│   │   ├── dashboard/page.tsx
│   │   ├── settings/page.tsx
│   │   ├── billing/page.tsx
│   │   └── layout.tsx
│   ├── (marketing)/
│   │   ├── page.tsx
│   │   ├── pricing/page.tsx
│   │   └── layout.tsx
│   ├── api/
│   │   ├── auth/[...nextauth]/route.ts
│   │   ├── webhooks/stripe/route.ts
│   │   ├── billing/checkout/route.ts
│   │   └── billing/portal/route.ts
│   └── layout.tsx
├── components/
│   ├── ui/
│   ├── auth/
│   │   ├── login-form.tsx
│   │   └── register-form.tsx
│   ├── dashboard/
│   │   ├── sidebar.tsx
│   │   ├── header.tsx
│   │   └── stats-card.tsx
│   ├── marketing/
│   │   ├── hero.tsx
│   │   ├── features.tsx
│   │   ├── pricing.tsx
│   │   └── footer.tsx
│   └── billing/
│       ├── plan-card.tsx
│       └── usage-meter.tsx
├── lib/
│   ├── auth.ts
│   ├── db.ts
│   ├── stripe.ts
│   ├── validations.ts
│   └── utils.ts
├── db/
│   ├── schema.ts
│   └── migrations/
├── hooks/
│   ├── use-subscription.ts
│   └── use-user.ts
├── types/index.ts
├── middleware.ts
├── .env.example
├── drizzle.config.ts
└── next.config.ts
```

---

## 核心组件模式

### 身份验证配置 (NextAuth)

```typescript
// lib/auth.ts
import { NextAuthOptions } from "next-auth"
import GoogleProvider from "next-auth/providers/google"
import { DrizzleAdapter } from "@auth/drizzle-adapter"
import { db } from "./db"

export const authOptions: NextAuthOptions = {
  adapter: DrizzleAdapter(db),
  providers: [
    GoogleProvider({
      clientId: process.env.GOOGLE_CLIENT_ID!,
      clientSecret: process.env.GOOGLE_CLIENT_SECRET!,
    }),
  ],
  callbacks: {
    session: async ({ session, user }) => ({
      ...session,
      user: {
        ...session.user,
        id: user.id,
        subscriptionStatus: user.subscriptionStatus,
      },
    }),
  },
  pages: { signIn: "/login" },
}
```

### 数据库架构 (Drizzle + NeonDB)

```typescript
// db/schema.ts
import { pgTable, text, timestamp, integer } from "drizzle-orm/pg-core"

export const users = pgTable("users", {
  id: text("id").primaryKey().$defaultFn(() => crypto.randomUUID()),
  name: text("name"),
  email: text("email").notNull().unique(),
  emailVerified: timestamp("emailVerified"),
  image: text("image"),
  stripeCustomerId: text("stripe_customer_id").unique(),
  stripeSubscriptionId: text("stripe_subscription_id"),
  stripePriceId: text("stripe_price_id"),
  stripeCurrentPeriodEnd: timestamp("stripe_current_period_end"),
  createdAt: timestamp("created_at").defaultNow().notNull(),
})

export const accounts = pgTable("accounts", {
  userId: text("user_id").notNull().references(() => users.id, { onDelete: "cascade" }),
  type: text("type").notNull(),
  provider: text("provider").notNull(),
  providerAccountId: text("provider_account_id").notNull(),
  refresh_token: text("refresh_token"),
  access_token: text("access_token"),
  expires_at: integer("expires_at"),
})
```

### Stripe 结账路由

```typescript
// app/api/billing/checkout/route.ts
import { NextResponse } from "next/server"
import { getServerSession } from "next-auth"
import { authOptions } from "@/lib/auth"
import { stripe } from "@/lib/stripe"
import { db } from "@/lib/db"
import { users } from "@/db/schema"
import { eq } from "drizzle-orm"

export async function POST(req: Request) {
  const session = await getServerSession(authOptions)
  if (!session?.user) return NextResponse.json({ error: "Unauthorized" }, { status: 401 })

  const { priceId } = await req.json()
  const [user] = await db.select().from(users).where(eq(users.id, session.user.id))

  let customerId = user.stripeCustomerId
  if (!customerId) {
    const customer = await stripe.customers.create({ email: session.user.email! })
    customerId = customer.id
    await db.update(users).set({ stripeCustomerId: customerId }).where(eq(users.id, user.id))
  }

  const checkoutSession = await stripe.checkout.sessions.create({
    customer: customerId,
    mode: "subscription",
    payment_method_types: ["card"],
    line_items: [{ price: priceId, quantity: 1 }],
    success_url: `${process.env.NEXT_PUBLIC_APP_URL}/dashboard?upgraded=true`,
    cancel_url: `${process.env.NEXT_PUBLIC_APP_URL}/pricing`,
    subscription_data: { trial_period_days: 14 },
  })

  return NextResponse.json({ url: checkoutSession.url })
}
```

### 中间件
```typescript
// middleware.ts
import { withAuth } from "next-auth/middleware"
import { NextResponse } from "next/server"

export default withAuth(
  function middleware(req) {
    const token = req.nextauth.token
    if (req.nextUrl.pathname.startsWith("/dashboard") && !token) {
      return NextResponse.redirect(new URL("/login", req.url))
    }
  },
  { callbacks: { authorized: ({ token }) => !!token } }
)

export const config = {
  matcher: ["/dashboard/:path*", "/settings/:path*", "/billing/:path*"],
}
```

### 环境变量模板

```bash
# .env.example
NEXT_PUBLIC_APP_URL=http://localhost:3000
DATABASE_URL=postgresql://user:pass@ep-xxx.us-east-1.aws.neon.tech/neondb?sslmode=require
NEXTAUTH_SECRET=generate-with-openssl-rand-base64-32
NEXTAUTH_URL=http://localhost:3000
GOOGLE_CLIENT_ID=
GOOGLE_CLIENT_SECRET=
STRIPE_SECRET_KEY=sk_test_...
STRIPE_WEBHOOK_SECRET=whsec_...
NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY=pk_test_...
STRIPE_PRO_PRICE_ID=price_...
```

---

## 脚手架检查清单

以下阶段必须按顺序完成。**在继续下一步之前，请在每个阶段结束时进行验证。**

### 第 1 阶段 — 基础
- [ ] 1. 使用 TypeScript 和 App Router 初始化 Next.js
- [ ] 2. 使用自定义主题令牌配置 Tailwind CSS
- [ ] 3. 安装并配置 shadcn/ui
- [ ] 4. 配置 ESLint + Prettier
- [ ] 5. 创建包含所有必需变量的 `.env.example`

✅ **验证：** 运行 `npm run build` — 不应出现 TypeScript 或 lint 错误。  
🔧 **如果构建失败：** 检查 `tsconfig.json` 路径，并确保已安装所有 shadcn/ui 的对等依赖项 (peer dependencies)。

### 第 2 阶段 — 数据库
- [ ] 6. 安装并配置 Drizzle ORM
- [ ] 7. 编写 Schema（users, accounts, sessions, verification_tokens）
- [ ] 8. 生成并应用初始迁移 (migration)
- [ ] 9. 从 `lib/db.ts` 导出数据库客户端单例 (singleton)
- [ ] 10. 在本地环境中测试数据库连接

✅ **验证：** 在测试脚本中运行简单的 `db.select().from(users)` — 它应该返回一个空数组且不抛出错误。  
🔧 **如果数据库连接失败：** 验证 `DATABASE_URL` 格式是否包含 NeonDB/Supabase 所需的 `?sslmode=require`。检查是否已通过 `drizzle-kit push`（开发环境）或 `drizzle-kit migrate`（生产环境）应用迁移。

### 第 3 阶段 — 身份验证
- [ ] 11. 安装身份验证提供商 (NextAuth / Clerk / Supabase)
- [ ] 12. 配置 OAuth 提供商 (Google / GitHub)
- [ ] 13. 创建身份验证 API 路由
- [ ] 14. 会话 (Session) 回调添加用户 ID 和订阅状态
- [ ] 15. 中间件 (Middleware) 保护仪表板路由
- [ ] 16. 构建包含错误状态的登录和注册页面

✅ **验证：** 通过 OAuth 登录，确认会话用户具有 `id` 和 `subscriptionStatus`。尝试在没有会话的情况下访问 `/dashboard` — 您应该被重定向到 `/login`。  
🔧 **如果生产环境中出现退出登录循环：** 确保 `NEXTAUTH_SECRET` 已设置且在各部署中保持一致。如果出现 TypeScript 错误，请添加 `declare module "next-auth"` 以扩展会话类型。

### 第 4 阶段 — 支付
- [ ] 17. 使用 TypeScript 类型初始化 Stripe 客户端
- [ ] 18. 创建 Checkout 会话路由
- [ ] 19. 创建客户门户 (Customer portal) 路由
- [ ] 20. 带有签名验证的 Stripe Webhook 处理程序
- [ ] 21. Webhook 以幂等方式更新数据库中的用户订阅状态

✅ **验证：** 使用 `4242 4242 4242 4242` 测试卡完成 Stripe 测试结账。确认 `stripeSubscriptionId` 已写入数据库。重放 `checkout.session.completed` Webhook 事件并确认幂等性（没有重复的数据库写入）。  
🔧 **如果 Webhook 签名失败：** 在本地使用 `stripe listen --forward-to localhost:3000/api/webhooks/stripe` — 永远不要硬编码原始 Webhook 密钥。验证 `STRIPE_WEBHOOK_SECRET` 与监听器输出是否匹配。

### 第 5 阶段 — UI
- [ ] 22. 包含 Hero、功能、价格部分的落地页 (Landing page)
- [ ] 23. 包含侧边栏和响应式头部的仪表板布局
- [ ] 24. 显示当前计划和升级选项的账单页面
- [ ] 25. 包含个人资料更新表单和成功状态的设置页面

✅ **验证：** 运行 `npm run build` 进行最终生产构建检查。手动访问所有路由并确认没有布局破坏、缺失会话数据或水合 (hydration) 错误。

---

## 参考文件

如需额外指导，请在生成脚手架的同时生成以下配套参考文件：

- **`CUSTOMIZATION.md`** — 身份验证提供商、数据库选项、ORM 替代方案、支付提供商、UI 主题和计费模型（按席位、固定费率、按使用量计费）。
- **`PITFALLS.md`** — 常见失败模式：缺失 `NEXTAUTH_SECRET`、Webhook 密钥不匹配、Edge 运行时与 Drizzle 的冲突、未扩展的会话类型，以及开发与生产环境之间的迁移策略差异。
- **`BEST_PRACTICES.md`** — Stripe 单例模式、用于表单变更的 Server Actions、幂等 Webhook 处理程序、用于异步仪表板数据的 `Suspense` 边界、通过 `stripeCurrentPeriodEnd` 进行的服务端功能门控，以及使用 Upstash Redis + `@upstash/ratelimit` 在身份验证路由上进行的速率限制。
