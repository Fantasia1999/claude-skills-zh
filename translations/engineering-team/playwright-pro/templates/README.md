# 测试用例模板

55 个开箱即用、可参数化的 Playwright 测试模板。每个模板都包含 TypeScript 和 JavaScript 示例，并带有用于自定义的 `{{placeholder}}` 标记。

## 使用方法

当检测到匹配的场景时，`/pw:generate` 会加载模板。您也可以直接引用它们：

```
/pw:generate "login flow"  → 加载 templates/auth/login.md
```

## 模板索引

### 身份验证 (8)

| 模板 | 测试内容 |
|---|---|
| [login.md](auth/login.md) | 邮箱/密码登录、社交登录、记住我 |
| [logout.md](auth/logout.md) | 从导航栏退出、会话清理 |
| [sso.md](auth/sso.md) | SSO 重定向流、回调处理 |
| [mfa.md](auth/mfa.md) | 2FA 代码输入、备份代码 |
| [password-reset.md](auth/password-reset.md) | 请求重置、输入新密码、链接过期 |
| [session-timeout.md](auth/session-timeout.md) | 自动退出、会话刷新 |
| [remember-me.md](auth/remember-me.md) | 持久登录、Cookie 过期 |
| [rbac.md](auth/rbac.md) | 基于角色的访问控制、禁止访问页面 |

### CRUD 操作 (6)

| 模板 | 测试内容 |
|---|---|
| [create.md](crud/create.md) | 通过表单创建实体 |
| [read.md](crud/read.md) | 查看详情、列表视图 |
| [update.md](crud/update.md) | 编辑实体、内联编辑 |
| [delete.md](crud/delete.md) | 确认删除 |
| [bulk-operations.md](crud/bulk-operations.md) | 多选、批量操作 |
| [soft-delete.md](crud/soft-delete.md) | 归档、还原 |

### 结账 (6)

| 模板 | 测试内容 |
|---|---|
| [add-to-cart.md](checkout/add-to-cart.md) | 添加商品、更新购物车 |
| [update-quantity.md](checkout/update-quantity.md) | 增加、减少、移除 |
| [apply-coupon.md](checkout/apply-coupon.md) | 有效/无效/过期代码 |
| [payment.md](checkout/payment.md) | 银行卡表单、校验、处理 |
| [order-confirm.md](checkout/order-confirm.md) | 成功页面、订单详情 |
| [order-history.md](checkout/order-history.md) | 订单列表、分页 |

### 搜索与筛选 (5)

| 模板 | 测试内容 |
|---|---|
| [basic-search.md](search/basic-search.md) | 搜索输入、结果 |
| [filters.md](search/filters.md) | 类别、价格、复选框 |
| [sorting.md](search/sorting.md) | 按名称、日期、价格排序 |
| [pagination.md](search/pagination.md) | 页面导航、每页项目数 |
| [empty-state.md](search/empty-state.md) | 无结果、清除筛选 |

### 表单 (6)

| 模板 | 测试内容 |
|---|---|
| [single-step.md](forms/single-step.md) | 简单表单提交 |
| [multi-step.md](forms/multi-step.md) | 带有进度条的分步向导 |
| [validation.md](forms/validation.md) | 必填项、格式、内联错误 |
| [file-upload.md](forms/file-upload.md) | 单个、多个、拖拽上传 |
| [conditional-fields.md](forms/conditional-fields.md) | 根据选择显示/隐藏字段 |
| [autosave.md](forms/autosave.md) | 草稿保存、还原 |

### 仪表盘 (5)

| 模板 | 测试内容 |
|---|---|
| [data-loading.md](dashboard/data-loading.md) | 加载状态、骨架屏、数据 |
| [chart-rendering.md](dashboard/chart-rendering.md) | 图表可见性、工具提示 |
| [date-range-filter.md](dashboard/date-range-filter.md) | 日期选择器、预设值 |
| [export.md](dashboard/export.md) | CSV/PDF 下载 |
| [realtime-updates.md](dashboard/realtime-updates.md) | 实时数据、Websocket |

### 设置 (4)

| 模板 | 测试内容 |
|---|---|
| [profile-update.md](settings/profile-update.md) | 姓名、邮箱、头像 |
| [password-change.md](settings/password-change.md) | 当前密码 + 新密码 |
| [notification-prefs.md](settings/notification-prefs.md) | 切换、保存偏好设置 |
| [account-delete.md](settings/account-delete.md) | 确认注销 |

### 新手引导 (4)

| 模板 | 测试内容 |
|---|---|
| [registration.md](onboarding/registration.md) | 注册表单、校验 |
| [email-verification.md](onboarding/email-verification.md) | 验证链接、重发 |
| [welcome-tour.md](onboarding/welcome-tour.md) | 步骤导览、跳过 |
| [first-time-setup.md](onboarding/first-time-setup.md) | 初始配置 |

### 通知 (3)

| 模板 | 测试内容 |
|---|---|
| [in-app.md](notifications/in-app.md) | 徽标、下拉列表、标记为已读 |
| [toast-messages.md](notifications/toast-messages.md) | 成功/错误提示框 |
| [notification-center.md](notifications/notification-center.md) | 列表、筛选、清除 |

### API 测试 (5)

| 模板 | 测试内容 |
|---|---|
| [rest-crud.md](api/rest-crud.md) | GET/POST/PUT/DELETE |
| [graphql.md](api/graphql.md) | Query、Mutation |
| [auth-headers.md](api/auth-headers.md) | Token、过期、刷新 |
| [error-responses.md](api/error-responses.md) | 400-500 状态码处理 |
| [rate-limiting.md](api/rate-limiting.md) | 速率限制、Retry-After |

### 无障碍访问 (3)

| 模板 | 测试内容 |
|---|---|
| [keyboard-navigation.md](accessibility/keyboard-navigation.md) | Tab 顺序、焦点 |
| [screen-reader.md](accessibility/screen-reader.md) | ARIA 标签、动态区域 (live regions) |
| [color-contrast.md](accessibility/color-contrast.md) | 对比度 |
