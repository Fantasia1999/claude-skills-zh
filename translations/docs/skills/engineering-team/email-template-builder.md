---
title: "邮件模板构建器"
description: "邮件模板构建器 - 来自工程（核心）领域的 Claude Code 技能。"
---

# 邮件模板构建器

**领域：** 工程（核心） | **技能：** `email-template-builder` | **来源：** [`engineering-team/email-template-builder/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/email-template-builder/SKILL.md)

---


# 邮件模板构建器

**级别：** 强大  
**类别：** 工程团队  
**领域：** 事务性邮件 / 通信基础设施

---

## 概述

构建完整的事务性邮件系统：React Email 模板、服务商集成、预览服务器、i18n 支持、深色模式、垃圾邮件优化和分析追踪。输出适用于 Resend、Postmark、SendGrid 或 AWS SES 的生产就绪代码。

---

## 核心能力

- React Email 模板（欢迎、验证、重置密码、发票、通知、摘要）
- MJML 模板以实现最大程度的邮件客户端兼容性
- 支持多服务商的统一发送接口
- 支持热重载的本地预览服务器
- 带有类型化翻译键的 i18n/本地化支持
- 使用媒体查询支持深色模式
- 垃圾邮件评分优化清单
- 使用 UTM 参数进行打开/点击追踪

---

## 适用场景

- 为新产品设置事务性邮件
- 从旧邮件系统迁移
- 添加新的邮件类型（发票、摘要、通知）
- 调试邮件送达率问题
- 为邮件模板实现 i18n

---

## 项目结构

```
emails/
├── components/
│   ├── layout/
│   │   ├── email-layout.tsx       # 包含品牌页眉/页脚的基础布局
│   │   └── email-button.tsx       # CTA 按钮组件
│   ├── partials/
│   │   ├── header.tsx
│   │   └── footer.tsx
├── templates/
│   ├── welcome.tsx
│   ├── verify-email.tsx
│   ├── password-reset.tsx
│   ├── invoice.tsx
│   ├── notification.tsx
│   └── weekly-digest.tsx
├── lib/
│   ├── send.ts                    # 统一发送函数
│   ├── providers/
│   │   ├── resend.ts
│   │   ├── postmark.ts
│   │   └── ses.ts
│   └── tracking.ts                # UTM + 分析
├── i18n/
│   ├── en.ts
│   └── de.ts
└── preview/                       # 开发预览服务器
    └── server.ts
```

---

## 基础邮件布局

```tsx
// emails/components/layout/email-layout.tsx
import {
  Body, Container, Head, Html, Img, Preview, Section, Text, Hr, Font
} from "@react-email/components"

interface EmailLayoutProps {
  preview: string
  children: React.ReactNode
}

export function EmailLayout({ preview, children }: EmailLayoutProps) {
  return (
    <Html lang="en">
      <Head>
        <Font
          fontFamily="Inter"
          fallbackFontFamily="Arial"
          webFont={{ url: "https://fonts.gstatic.com/s/inter/v13/UcCO3FwrK3iLTeHuS_nVMrMxCp50SjIw2boKoduKmMEVuLyfAZ9hiJ-Ek-_EeA.woff2", format: "woff2" }}
          fontWeight={400}
          fontStyle="normal"
        />
        {/* 深色模式样式 */}
        <style>{`
          @media (prefers-color-scheme: dark) {
            .email-body { background-color: #0f0f0f !important; }
            .email-container { background-color: #1a1a1a !important; }
            .email-text { color: #e5e5e5 !important; }
            .email-heading { color: #ffffff !important; }
            .email-divider { border-color: #333333 !important; }
          }
        `}</style>
      </Head>
      <Preview>{preview}</Preview>
      <Body className="email-body" style={styles.body}>
        <Container className="email-container" style={styles.container}>
          {/* 页眉 */}
          <Section style={styles.header}>
            <Img src="https://yourapp.com/logo.png" width={120} height={40} alt="MyApp" />
          </Section>
          
          {/* 内容 */}
          <Section style={styles.content}>
            {children}
          </Section>
          
          {/* 页脚 */}
          <Hr style={styles.divider} />
          <Section style={styles.footer}>
            <Text style={styles.footerText}>
              MyApp Inc. · 123 Main St · San Francisco, CA 94105
            </Text>
            <Text style={styles.footerText}>
              <a href="{{unsubscribe_url}}" style={styles.link}>退订</a>
              {" · "}
              <a href="https://yourapp.com/privacy" style={styles.link}>隐私政策</a>
            </Text>
          </Section>
        </Container>
      </Body>
    </Html>
  )
}

const styles = {
  body: { backgroundColor: "#f5f5f5", fontFamily: "Inter, Arial, sans-serif" },
  container: { maxWidth: "600px", margin: "0 auto", backgroundColor: "#ffffff", borderRadius: "8px", overflow: "hidden" },
  header: { padding: "24px 32px", borderBottom: "1px solid #e5e5e5" },
  content: { padding: "32px" },
  divider: { borderColor: "#e5e5e5", margin: "0 32px" },
  footer: { padding: "24px 32px" },
  footerText: { fontSize: "12px", color: "#6b7280", textAlign: "center" as const, margin: "4px 0" },
  link: { color: "#6b7280", textDecoration: "underline" },
}
```

---

## 欢迎邮件

```tsx
// emails/templates/welcome.tsx
import { Button, Heading, Text } from "@react-email/components"
import { EmailLayout } from "../components/layout/email-layout"

interface WelcomeEmailProps {
  name: "string"
  confirmUrl: string
  trialDays?: number
}

export function WelcomeEmail({ name, confirmUrl, trialDays = 14 }: WelcomeEmailProps) {
  return (
    <EmailLayout preview={`欢迎来到 MyApp，${name}！请确认您的电子邮件以开始使用。`}>
      <Heading style={styles.h1}>欢迎来到 MyApp，{name}！</Heading>
      <Text style={styles.text}>
        我们很高兴您能加入。您有 {trialDays} 天的时间来探索 MyApp 提供的所有功能 —— 无需信用卡。
      </Text>
      <Text style={styles.text}>
        首先，请确认您的电子邮箱地址以激活您的账户：
      </Text>
      <Button href={confirmUrl} style={styles.button}>
        确认电子邮箱地址
      </Button>
      <Text style={styles.hint}>
        按钮无法工作？请复制此链接并粘贴到浏览器中：
        <br />
        <a href={confirmUrl} style={styles.link}>{confirmUrl}</a>
      </Text>
      <Text style={styles.text}>
        确认后，您可以：
      </Text>
      <ul style={styles.list}>
        <li>在 2 分钟内连接您的第一个项目</li>
        <li>邀请您的团队（最多 3 名成员免费）</li>
        <li>设置 Slack 通知</li>
      </ul>
    </EmailLayout>
  )
}

export default WelcomeEmail

const styles = {
  h1: { fontSize: "28px", fontWeight: "700", color: "#111827", margin: "0 0 16px" },
  text: { fontSize: "16px", lineHeight: "1.6", color: "#374151", margin: "0 0 16px" },
  button: { backgroundColor: "#4f46e5", color: "#ffffff", borderRadius: "6px", fontSize: "16px", fontWeight: "600", padding: "12px 24px", textDecoration: "none", display: "inline-block", margin: "8px 0 24px" },
  hint: { fontSize: "13px", color: "#6b7280" },
  link: { color: "#4f46e5" },
  list: { fontSize: "16px", lineHeight: "1.8", color: "#374151", paddingLeft: "20px" },
}
```

---

## 发票邮件

```tsx
// emails/templates/invoice.tsx
import { Row, Column, Section, Heading, Text, Hr, Button } from "@react-email/components"
import { EmailLayout } from "../components/layout/email-layout"

interface InvoiceItem { description: string; amount: number }

interface InvoiceEmailProps {
  name: "string"
  invoiceNumber: string
  invoiceDate: string
  dueDate: string
  items: InvoiceItem[]
  total: number
  currency: string
  downloadUrl: string
}

export function InvoiceEmail({ name, invoiceNumber, invoiceDate, dueDate, items, total, currency = "USD", downloadUrl }: InvoiceEmailProps) {
  const formatter = new Intl.NumberFormat("en-US", { style: "currency", currency })

  return (
    <EmailLayout preview={`发票 ${invoiceNumber} - ${formatter.format(total / 100)}`}>
      <Heading style={styles.h1}>发票 #{invoiceNumber}</Heading>
      <Text style={styles.text}>您好 {name},</Text>
      <Text style={styles.text}>这是来自 MyApp 的发票。感谢您一直以来的支持。</Text>

      {/* 发票元数据 */}
      <Section style={styles.metaBox}>
        <Row>
          <Column><Text style={styles.metaLabel}>发票日期</Text><Text style={styles.metaValue}>{invoiceDate}</Text></Column>
          <Column><Text style={styles.metaLabel}>截止日期</Text><Text style={styles.metaValue}>{dueDate}</Text></Column>
          <Column><Text style={styles.metaLabel}>应付金额</Text><Text style={styles.metaValueLarge}>{formatter.format(total / 100)}</Text></Column>
        </Row>
      </Section>

      {/* 费用明细 */}
      <Section style={styles.table}>
        <Row style={styles.tableHeader}>
          <Column><Text style={styles.tableHeaderText}>描述</Text></Column>
          <Column><Text style={{ ...styles.tableHeaderText, textAlign: "right" }}>金额</Text></Column>
        </Row>
        {items.map((item, i) => (
          <Row key={i} style={i % 2 === 0 ? styles.tableRowEven : styles.tableRowOdd}>
            <Column><Text style={styles.tableCell}>{item.description}</Text></Column>
            <Column><Text style={{ ...styles.tableCell, textAlign: "right" }}>{formatter.format(item.amount / 100)}</Text></Column>
          </Row>
        ))}
        <Hr style={styles.divider} />
        <Row>
          <Column><Text style={styles.totalLabel}>总计</Text></Column>
          <Column><Text style={styles.totalValue}>{formatter.format(total / 100)}</Text></Column>
        </Row>
      </Section>

      <Button href={downloadUrl} style={styles.button}>下载 PDF 发票</Button>
    </EmailLayout>
  )
}

export default InvoiceEmail

const styles = {
  h1: { fontSize: "24px", fontWeight: "700", color: "#111827", margin: "0 0 16px" },
  text: { fontSize: "15px", lineHeight: "1.6", color: "#374151", margin: "0 0 12px" },
  metaBox: { backgroundColor: "#f9fafb", borderRadius: "8px", padding: "16px", margin: "16px 0" },
  metaLabel: { fontSize: "12px", color: "#6b7280", fontWeight: "600", textTransform: "uppercase" as const, margin: "0 0 4px" },
  metaValue: { fontSize: "14px", color: "#111827", margin: 0 },
  metaValueLarge: { fontSize: "20px", fontWeight: "700", color: "#4f46e5", margin: 0 },
  table: { width: "100%", margin: "16px 0" },
  tableHeader: { backgroundColor: "#f3f4f6", borderRadius: "4px" },
  tableHeaderText: { fontSize: "12px", fontWeight: "600", color: "#374151", padding: "8px 12px", textTransform: "uppercase" as const },
  tableRowEven: { backgroundColor: "#ffffff" },
  tableRowOdd: { backgroundColor: "#f9fafb" },
  tableCell: { fontSize: "14px", color: "#374151", padding: "10px 12px" },
  divider: { borderColor: "#e5e5e5", margin: "8px 0" },
  totalLabel: { fontSize: "16px", fontWeight: "700", color: "#111827", padding: "8px 12px" },
  totalValue: { fontSize: "16px", fontWeight: "700", color: "#111827", textAlign: "right" as const, padding: "8px 12px" },
  button: { backgroundColor: "#4f46e5", color: "#fff", borderRadius: "6px", padding: "12px 24px", fontSize: "15px", fontWeight: "600", textDecoration: "none" },
}
```

---

## 统一发送函数

```typescript
// emails/lib/send.ts
import { Resend } from "resend"
import { render } from "@react-email/render"
import { WelcomeEmail } from "../templates/welcome"
import { InvoiceEmail } from "../templates/invoice"
import { addTrackingParams } from "./tracking"

const resend = new Resend(process.env.RESEND_API_KEY)

type EmailPayload =
  | { type: "welcome"; props: Parameters<typeof WelcomeEmail>[0] }
  | { type: "invoice"; props: Parameters<typeof InvoiceEmail>[0] }

export async function sendEmail(to: string, payload: EmailPayload) {
  const templates = {
    welcome: { component: WelcomeEmail, subject: "欢迎来到 MyApp —— 请确认您的电子邮箱" },
    invoice: { component: InvoiceEmail, subject: `来自 MyApp 的发票` },
  }

  const template = templates[payload.type]
  const html = render(template.component(payload.props as any))
  const trackedHtml = addTrackingParams(html, { campaign: payload.type })

  const result = await resend.emails.send({
    from: "MyApp <hello@yourapp.com>",
    to,
    subject: template.subject,
    html: trackedHtml,
    tags: [{ name: "email-type", value: payload.type }],
  })

  return result
}
```

---

## 预览服务器设置

```typescript
// package.json scripts
{
  "scripts": {
    "email:dev": "email dev --dir emails/templates --port 3001",
    "email:build": "email export --dir emails/templates --outDir emails/out"
  }
}

// 运行: npm run email:dev
// 打开: http://localhost:3001
// 显示所有模板，支持实时预览和热重载
```

---

## i18n 支持

```typescript
// emails/i18n/en.ts
export const en = {
  welcome: {
    preview: (name: string) => `Welcome to MyApp, ${name}!`,
    heading: (name: string) => `Welcome to MyApp, ${name}!`,
    body: (days: number) => `You've got ${days} days to explore everything.`,
    cta: "Confirm Email Address",
  },
}

// emails/i18n/de.ts
export const de = {
  welcome: {
    preview: (name: string) => `Willkommen bei MyApp, ${name}!`,
    heading: (name: string) => `Willkommen bei MyApp, ${name}!`,
    body: (days: number) => `Du hast ${days} Tage Zeit, alles zu erkunden.`,
    cta: "E-Mail-Adresse bestätigen",
  },
}

// 在模板中使用
import { en, de } from "../i18n"
const t = locale === "de" ? de : en
```

---

## 垃圾邮件评分优化清单

- [ ] 发送者域名已配置 SPF、DKIM 和 DMARC 记录
- [ ] “发件人”地址使用您自己的域名（而非 gmail.com/hotmail.com）
- [ ] 邮件主题少于 50 个字符，不全是全大写，不含“免费!!!”等字眼
- [ ] 文字与图片比例：文字至少占 60%
- [ ] HTML 版邮件同时包含纯文本版
- [ ] 每封营销邮件中都包含退订链接（符合 CAN-SPAM, GDPR）
- [ ] 不使用短链接 —— 使用完整的品牌化链接
- [ ] 主题中不含高风险词汇：“保证”、“无风险”、“限时优惠”等
- [ ] 每封邮件只有一个 CTA —— 不要放 5 个不同的按钮
- [ ] 每张图片都配有 alt 替代文本
- [ ] HTML 格式正确 —— 无损坏标签
- [ ] 首次发送前使用 Mail-Tester.com 进行测试（目标评分：9+/10）

---

## 分析追踪

```typescript
// emails/lib/tracking.ts
interface TrackingParams {
  campaign: string
  medium?: string
  source?: string
}

export function addTrackingParams(html: string, params: TrackingParams): string {
  const utmString = new URLSearchParams({
    utm_source: params.source ?? "email",
    utm_medium: params.medium ?? "transactional",
    utm_campaign: params.campaign,
  }).toString()

  // 为邮件中的所有链接添加 UTM 参数
  return html.replace(/href="(https?:\/\/[^"]+)"/g, (match, url) => {
    const separator = url.includes("?") ? "&" : "?"
    return `href="${url}${separator}${utmString}"`
  })
}
```

---

## 常见坑点

- **必须使用行内样式** —— 大多数邮件客户端会剥离 `<head>` 中的样式；React Email 会自动处理此问题
- **最大宽度 600px** —— 任何更宽的布局在 Gmail 移动端都会崩溃
- **不支持 flexbox/grid** —— 使用 react-email 提供的 `<Row>` 和 `<Column>`，而非 CSS grid
- **深色模式媒体查询** —— 必须使用 `!important` 来覆盖行内样式
- **缺失纯文本版** —— 所有主流服务商都有纯文本字段；请务必填充它
- **事务性 vs 营销性** —— 使用独立的发送域名/IP 以保护送达率
