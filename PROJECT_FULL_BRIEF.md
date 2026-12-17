# FoodBridge Platform — Full Technical & Presentation Brief

> **Generated from live workspace analysis** (`FoodBridge.slnx` · .NET 10 / ASP.NET Core 10 · EF Core 10 · SQL Server · SignalR · Vanilla JS SPA)  
> **Note on Security:** No secret values or private keys are included in this document; only configuration key names are referenced. Pre-seeded development test accounts from `DbInitializer.cs` are included for local testing.

---

## 1. Presentation Content Brief (For Intro & Overview Slides)

### Project Name & Tagline
- **Project Name:** **FoodBridge Platform** — *Food Surplus Management & Charity Redistribution System*
- **Tagline / 2-Sentence Summary:** FoodBridge is a full-stack digital redistribution platform that connects verified food providers (restaurants, hotels, bakeries, and catering enterprises) with verified charitable organizations to rescue edible surplus food before it spoils. It coordinates real-time donation publishing, conflict-free reservation workflows, pickup logistics, mutual partner ratings, and full administrative governance across Egypt.

### Problem & Solution
- **The Problem:** Hospitality businesses (restaurants, hotels, bakeries, caterers) discard large quantities of fresh, edible surplus food daily—driving food waste and landfill methane emissions—while local charities, food banks, and shelters struggle with unpredictable food supply and manual phone/spreadsheet coordination. Without strict verification, food-safety disclosures, and concurrency controls, ad-hoc sharing leads to double-bookings, missed pickups, expired waste, and unverified actors.
- **How FoodBridge Solves It:**
  1. **Zero-Trust Verification Gate:** Every Food Provider and Charity must register and be explicitly approved by a Platform Administrator (`IsVerified = true`) before signing in, publishing donations, or reserving food.
  2. **Structured Food-Safety Listings:** Providers publish surplus batches with quantities (enforcing minimum practical thresholds like ≥ 1 kg / ≥ 1 L), preparation times, pickup deadlines, storage conditions, allergens, and photos.
  3. **Conflict-Free Reservation Lifecycle:** Charities discover and request available donations; Providers schedule confirmed pickup windows, automatically declining competing pending requests and protecting concurrent updates with SQL Server `RowVersion` optimistic concurrency.
  4. **24/7 Automation & Real-Time Alerts:** SignalR pushes instant notifications across all portals, while background hosted services automatically expire overdue listings every minute and send 2-hour pickup reminders every 2 minutes.
  5. **Governance & Transparency:** Administrators monitor verification queues, dispute/problem reports, expired food waste, brute-force security lockouts, maintenance mode, and an immutable Audit Trail.

### Target Users / Roles
| Role (`IdentityRole`) | `UserType` Enum | Capabilities & Portal Scope |
|---|---|---|
| **Food Provider** (`Provider`) | `UserType.FoodProvider` | Register organization (pending admin approval); once verified: publish/edit/mark-unavailable surplus food listings (with photo upload or image URL), review incoming charity requests, accept (confirming pickup time & location) or reject requests, mark food Ready for Pickup, rate charities after completion, view personal impact stats & history. |
| **Charity Organization** (`Charity`) | `UserType.Charity` | Register organization with target community description (pending admin approval); once verified: browse/search/filter available surplus donations, submit reservation requests, cancel reservations (blocked within 2 hours of scheduled pickup), confirm pickup completion, report pickup disputes/problems, rate providers after completion, track received impact stats. |
| **Platform Administrator** (`Admin`) | `UserType.Administrator` | Full platform governance: approve or reject/suspend pending organizations, search/filter/suspend/reactivate users (with lockout reset and self-suspension protection), create additional admin accounts, moderate reported listings/reviews, resolve pickup disputes, take action on expired food waste (`WarnProvider` / `SuspendProvider` / `Dismiss`), toggle real-time Maintenance Mode, and inspect the enriched Audit Trail. |
| **Unauthenticated Guest** | — | View Landing Page, public platform impact statistics (`GET /api/reports/platform`), interactive Egypt coverage map, and maintenance status; cannot browse protected listings or invoke operational endpoints without signing in. |

### Core Features & Business Modules
- **Role-Based Registration & Mandatory Admin Verification:** Separate onboarding flows for Providers and Charities, instant SignalR alert to Admins on registration, HTTP 403 pending-verification block until approved, and `[Authorize(Policy = "VerifiedOnly")]` enforcement.
- **Surplus Food Listing Management:** Create via `multipart/form-data` (local file upload to `wwwroot/uploads/listings/`) or JSON (with validated `ImageUrl`), category-aware fallback imagery across 8 `FoodCategory` types, edit (Available only) with optimistic concurrency (`RowVersion`), mark unavailable, and community reporting.
- **Discovery, Search & Multi-Criteria Filtering:** Paginated browsing with filters by food category, provider type, availability date, search term, and sort order (`newest`, `deadline`, `quantity`).
- **End-to-End Reservation State Machine:** `Pending` → `Accepted` → `ReadyForPickup` → `Completed` (plus `Rejected`, `Cancelled`, `ProblemReported`), automatic rejection of competing pending requests on acceptance, automatic listing restoration on cancellation, and a **2-hour pre-pickup cancellation lock**.
- **Mutual Partner Review & Rating System:** Bidirectional 1–5 star ratings + comments permitted only on `Completed` reservations, enforced by a composite unique database index `(ReservationId, ReviewerId)`, with provider average rating aggregation and abuse reporting.
- **Real-Time Notifications (SignalR):** Persistent DB notifications + live WebSocket/SignalR pushes to per-user groups (`user-{userId}`), live badge updates, and instant forced logout + suspension screen when an active user is suspended.
- **24/7 Background Hosted Services:** `ListingExpirationHostedService` (runs every 1 minute to expire overdue listings and notify providers) and `PickupReminderHostedService` (runs every 2 minutes to dispatch deduplicated 2-hour pickup reminders to both parties).
- **Brute-Force Protection & Security Auditing:** ASP.NET Core Identity lockout after 10 consecutive failed login attempts (15-minute lockout) with automatic `AutoSecuritySuspension` audit log entry and admin unlock/reactivation controls.
- **Real-Time Maintenance Mode:** Database-persisted (`SystemSettings`) maintenance switch that blocks non-Admin API traffic with HTTP 503 via custom middleware and broadcasts `MaintenanceModeChanged` to all connected clients via SignalR.
- **Analytics, Impact Dashboards & Egypt Map:** Public platform impact KPIs, Chart.js category & 6-month trend charts, Provider/Charity personal stats & filtered histories, and an interactive Leaflet.js map covering 7 Egyptian logistics hubs across 18+ governorates.
- **Bilingual RTL/LTR & Responsive UI:** Arabic (default RTL) and English (LTR) switching (`i18n.js`), Light/Dark theme (`theme.js`), and desktop + mobile bottom-bar navigation.

### High-Level User Journey / Workflow
1. **Onboarding & Trust Gate:** A restaurant (`Provider`) or charity (`Charity`) submits its registration form → account is saved with `IsVerified = false` (no JWT issued) → Platform Admin receives a real-time `New Verification Request` notification → Admin reviews organization details in the Admin Suite and clicks **Approve** (`IsVerified = true`).
2. **Publishing Surplus:** The verified Provider signs in, opens the Provider Portal, and posts a food batch (name, category, quantity, unit, preparation time, pickup deadline, storage conditions, allergens, pickup address, and image).
3. **Discovery & Reservation:** A verified Charity browses live donations in the Explore view, filters by category/deadline, opens listing details, and clicks **Request Reservation** (`Pending`). The Provider receives an instant SignalR notification.
4. **Scheduling & Handoff:** The Provider accepts the request and confirms the exact `PickupDateTime` and `ConfirmedLocation`. The listing moves to `Reserved`, any competing pending requests are auto-rejected with notifications, and the Provider later marks the batch **Ready for Pickup**.
5. **Pickup, Completion & Rating:** Both parties receive an automated 2-hour pickup reminder. After collecting the food, the Charity marks the reservation **Completed** (or reports a pickup problem for Admin dispute resolution). Both Charity and Provider then submit mutual 1–5 star reviews, and the rescued quantity immediately updates all Impact Dashboards.

### Tech Stack & Why
| Layer / Area | Technology / Library | Exact Role in FoodBridge |
|---|---|---|
| **Runtime & Language** | **.NET 10 (`net10.0`) & C# 13** | Core server runtime and modern language features across all 5 projects. |
| **Web API & Static Host** | **ASP.NET Core 10 Web API** | RESTful controllers (`api/*`), custom middleware pipeline, and hosting the SPA from `wwwroot/`. |
| **ORM & Data Access** | **Entity Framework Core 10.0.13** (`SqlServer` & `InMemory`) | Strongly-typed data access, Fluent API schema/indexes, `RowVersion` concurrency, and in-memory test DBs. |
| **Relational Database** | **Microsoft SQL Server** (`(localdb)\MSSQLLocalDB`) | Primary persistence store for Identity tables, listings, reservations, reviews, notifications, audit logs, and settings. |
| **Auth & Security** | **ASP.NET Core Identity 10 + JWT Bearer (`10.0.13`) + `System.IdentityModel.Tokens.Jwt` (`8.23.0`)** | Password hashing, role management, brute-force lockout, HS256 JWT issuance/validation, and policy-based authorization. |
| **Real-Time Messaging** | **ASP.NET Core SignalR + `@microsoft/signalr` JS (`8.0.0`)** | Bi-directional push notifications (`ReceiveNotification`) and global maintenance broadcasts (`MaintenanceModeChanged`). |
| **API Documentation** | **Swashbuckle.AspNetCore (`6.6.2`)** | Interactive Swagger UI (`/swagger`) with Bearer JWT security definition for endpoint testing. |
| **Frontend UI & Styling** | **HTML5, Modular Vanilla JavaScript (ES6+), Tailwind CSS (CDN), Font Awesome `6.5.1`** | Zero-build bilingual (AR/EN) single-page web application with role-scoped portals and dark mode. |
| **Data Viz & Mapping** | **Chart.js (CDN) & Leaflet.js (`1.9.4`)** | Platform impact category/monthly charts and interactive Egypt hub coverage map. |
| **Automated Testing** | **xUnit (`2.9.3`), Moq (`4.21.0`), EF Core InMemory (`10.0.13`), PowerShell E2E Suite** | 22 unit/service tests covering concurrency, verification, expiration, moderation, maintenance, reviews, and reporting, plus live API script (`run_comprehensive_tests.ps1`). |
| **Live Demo Tunneling** | **Cloudflare Tunnel (`cloudflared.exe` + `start_live_share.bat`)** | Instant HTTPS public preview link for live graduation defense demos. |

### Architecture Summary
- **Pattern:** **Clean Architecture** combined with **ASP.NET Core Web API** + **Served Vanilla JS SPA** (no separate frontend build server required).
- **4 Core Layers (Dependency Direction Points Inward):**
  1. **`FoodBridge.Domain`** *(Innermost Core)*: Zero dependency on Infrastructure or Web; contains domain entities (`ApplicationUser`, `FoodListing`, `Reservation`, `Review`, `Notification`, `AuditLog`, `SystemSetting`) and enums.
  2. **`FoodBridge.Application`** *(Business Rules & Contracts)*: Depends only on `Domain` (and EF Core abstractions); defines `Result<T>`, DTOs, service interfaces, infrastructure port interfaces (`IApplicationDbContext`, `IJwtTokenGenerator`, `INotificationService`, `IEmailSenderService`, `IFileStorageService`, `ICurrentUserService`), and core business service implementations.
  3. **`FoodBridge.Infrastructure`** *(External Concerns & Persistence)*: Implements `FoodBridgeDbContext`, `DbInitializer`, SignalR `NotificationHub`, `MaintenanceModeMiddleware`, `JwtTokenGenerator`, `NotificationService`, `MaintenanceService`, `EmailSenderService`, `LocalFileStorageService`, and both `BackgroundService` workers. Registers everything cleanly via `AddInfrastructureServices()`.
  4. **`FoodBridge.Web`** *(Presentation / Composition Root)*: Entry point (`Program.cs`), 7 thin REST controllers, `CurrentUserService`, Swagger/JWT/CORS configuration, and the static SPA in `wwwroot/`.
- **Why Organized This Way:** Isolating business logic in `Application` behind interfaces makes core services directly unit-testable with `Moq` and `EF Core InMemory` (without spinning up SQL Server or HTTP), prevents circular dependencies, and allows swapping infrastructure implementations (e.g., replacing `EmailSenderService` with SMTP/SendGrid or `LocalFileStorageService` with Azure Blob Storage) without touching controllers or business rules. *(Note: Services query `IApplicationDbContext` `DbSet<T>` directly via EF Core rather than adding a redundant generic Repository wrapper.)*

---

## 2. Full Project Index & Folder Map

### Solution & Project Dependency Graph
- **Solution File:** `FoodBridge.slnx` (modern XML `.slnx` format)
- **Target Framework:** `.NET 10.0` (`net10.0`, `Nullable=enable`, `ImplicitUsings=enable`)
- **Startup Project:** `src/FoodBridge.Web/FoodBridge.Web.csproj` (`Microsoft.NET.Sdk.Web`)

| Project | SDK / Type | Direct Project References | Role |
|---|---|---|---|
| `src/FoodBridge.Domain` | Class Library (`net10.0`) | *(None)* | Core entities & domain enums |
| `src/FoodBridge.Application` | Class Library (`net10.0`) | `FoodBridge.Domain` | DTOs, `Result<T>`, interfaces, business logic services |
| `src/FoodBridge.Infrastructure` | Class Library (`net10.0`) | `FoodBridge.Domain`, `FoodBridge.Application` | EF Core `DbContext`, seeding, JWT, SignalR hub, middleware, background workers, DI registration |
| `src/FoodBridge.Web` **(Startup)** | Web App (`net10.0`) | `FoodBridge.Domain`, `FoodBridge.Application`, `FoodBridge.Infrastructure` | Composition root (`Program.cs`), API controllers, Swagger, static SPA (`wwwroot/`) |
| `tests/FoodBridge.Tests` | xUnit Test Project (`net10.0`) | `FoodBridge.Domain`, `FoodBridge.Application`, `FoodBridge.Infrastructure` | 22 automated unit/service tests using InMemory EF Core & Moq |

### Solution Directory Map
```text
FULL-STACK-DEPI-main/
├── FoodBridge.slnx                                 # .NET 10 solution file referencing all 5 projects
├── Directory.Build.props                           # Solution-wide MSBuild settings (suppresses NU1902/NU1903 noise)
├── README.md                                       # Comprehensive project overview, seeded accounts & setup docs
├── PROJECT_FULL_BRIEF.md                           # This technical & presentation brief
├── FoodBridge_Visual_Project_Map_AR.pdf            # 53-page Arabic visual architecture & code map PDF
├── run_comprehensive_tests.ps1                     # End-to-end live HTTP integration test script (PowerShell)
├── start_live_share.bat                            # One-click Cloudflare Tunnel launcher for live demos
├── database/
│   └── FoodBridgeDb.sql                            # Full T-SQL schema + seed snapshot script for SSMS inspection
├── presentation/
│   ├── FoodBridge_Presentation.html                # Interactive Arabic graduation presentation (38 slides, embedded images)
│   ├── FoodBridge_Presentation_EN.html             # Interactive English presentation
│   └── screenshots/                                # Captured AR/EN application screenshots
├── src/
│   ├── FoodBridge.Domain/
│   │   ├── Entities/
│   │   │   ├── ApplicationUser.cs                  # Extends IdentityUser with Org info, UserType, IsVerified, Status
│   │   │   ├── FoodListing.cs                      # Surplus food batch with food-safety disclosures & RowVersion
│   │   │   ├── Reservation.cs                      # Charity claim lifecycle, pickup details, disputes & RowVersion
│   │   │   ├── Review.cs                           # Mutual 1-5 star rating & comment linked to a completed Reservation
│   │   │   ├── Notification.cs                     # Per-user persisted notification record
│   │   │   ├── AuditLog.cs                         # Immutable admin & security action trail
│   │   │   └── SystemSetting.cs                    # Key-value system settings table (persists MaintenanceMode JSON)
│   │   └── Enums/
│   │       └── Enums.cs                            # UserType, UserStatus, FoodCategory, FoodListingStatus, ReservationStatus
│   ├── FoodBridge.Application/
│   │   ├── Common/
│   │   │   ├── Result.cs                           # Generic Result / Result<T> operation outcome wrapper
│   │   │   └── Interfaces/                         # Ports: IApplicationDbContext, ICurrentUserService, IJwtTokenGenerator,
│   │   │                                           #        INotificationService, IEmailSenderService, IFileStorageService
│   │   ├── DTOs/
│   │   │   ├── AuthDtos.cs                         # RegisterProvider/Charity, Login, AuthResponse, Profile, PasswordReset DTOs
│   │   │   ├── FoodListingDtos.cs                  # Create/Update/View/Filter FoodListing DTOs + PagedResult<T>
│   │   │   ├── ReservationDtos.cs                  # Request, Accept, Reject, Cancel, ReportProblem, ReservationDto
│   │   │   ├── ReviewDtos.cs                       # CreateReview, ReviewDto, ReportReview, ProviderReviewsSummaryDto
│   │   │   ├── AdminDtos.cs                        # DashboardStats, UserList/Filter, Moderation, WasteAction, CreateAdmin, AuditLog
│   │   │   ├── ReportDtos.cs                       # PlatformWideStats, ProviderStats, CharityStats, MonthlyImpact, HistoryFilter
│   │   │   ├── NotificationDtos.cs                 # NotificationDto
│   │   │   └── MaintenanceDtos.cs                  # MaintenanceModeStatusDto, ToggleMaintenanceModeDto
│   │   └── Services/
│   │       ├── Interfaces/                         # IAuthService, IFoodListingService, IReservationService, IReviewService,
│   │       │                                       # IAdminService, IReportingService, IMaintenanceService
│   │       └── Implementations/
│   │           ├── AuthService.cs                  # Registration (admin notify, no auto-JWT), Login (verification/lockout/suspension), Profile
│   │           ├── FoodListingService.cs           # Listing CRUD, min-qty validation, image upload/URL, discovery, auto-expiry
│   │           ├── ReservationService.cs           # Request/Accept/Reject/Ready/Complete/Cancel (2h rule)/Problem/Reminders
│   │           ├── ReviewService.cs                # Mutual review submission, duplicate prevention, provider summary, reporting
│   │           ├── AdminService.cs                 # Verification, user suspension/unlock, create-admin, moderation, waste actions, audit logs
│   │           └── ReportingService.cs             # Platform, Provider, and Charity KPIs + category/monthly aggregations + history filters
│   ├── FoodBridge.Infrastructure/
│   │   ├── DependencyInjection.cs                  # Extension method registering DbContext, Identity, services & hosted workers
│   │   ├── Data/
│   │   │   ├── FoodBridgeDbContext.cs              # IdentityDbContext + Fluent API constraints, indexes & RowVersion config
│   │   │   └── DbInitializer.cs                    # Auto-creates DB schema & seeds 3 roles, 10 accounts, 15 listings, reservations, reviews, logs
│   │   ├── Hubs/
│   │   │   └── NotificationHub.cs                  # SignalR hub mapping connected users to `user-{userId}` groups
│   │   ├── Middleware/
│   │   │   └── MaintenanceModeMiddleware.cs        # Blocks non-Admin API traffic with HTTP 503 when Maintenance Mode is active
│   │   ├── BackgroundServices/
│   │   │   ├── ListingExpirationHostedService.cs   # Background worker (every 1 min) expiring overdue food listings
│   │   │   └── PickupReminderHostedService.cs      # Background worker (every 2 min) sending deduplicated 2-hour pickup reminders
│   │   └── Services/
│   │       ├── JwtTokenGenerator.cs                # Signs HS256 JWTs with role, userId, org, isVerified, and status claims
│   │       ├── NotificationService.cs              # Saves Notification rows, pushes via SignalR Hub, and dispatches email logs
│   │       ├── MaintenanceService.cs               # Thread-safe singleton managing MaintenanceMode state in DB + SignalR broadcast
│   │       ├── EmailSenderService.cs               # Development email logger storing recent emails in ConcurrentBag for inspection
│   │       └── LocalFileStorageService.cs          # Saves/deletes uploaded food photos under `wwwroot/uploads/listings/`
│   └── FoodBridge.Web/
│       ├── Program.cs                              # App startup, DI, JWT Bearer, Authorization policies, CORS, Swagger, middleware & seeding
│       ├── appsettings.json                        # Connection string, JWT config keys, logging levels
│       ├── appsettings.Development.json            # Development logging overrides
│       ├── Properties/launchSettings.json          # Local dev HTTP (`5258`) and HTTPS (`7126`) profiles
│       ├── Services/CurrentUserService.cs          # Reads UserId, Email, Role, IsAuthenticated from HttpContext JWT claims
│       ├── Controllers/                            # 7 REST Controllers: Auth, FoodListings, Reservations, Reviews, Notifications, Reports, Admin
│       └── wwwroot/
│           ├── index.html                          # Main bilingual RTL/LTR SPA shell containing all views & modals
│           ├── css/                                # main.css, components.css, animations.css
│           └── js/
│               ├── config.js, app.js, ui.js        # API base, navigation router, toast/dialog helpers, global state
│               ├── auth.js                         # Sign-in, provider/charity registration, pending-verification & suspension screens
│               ├── signalr-client.js               # Live SignalR connection, real-time notifications, auto-logout on suspension
│               ├── maintenance.js, map.js          # Maintenance overlay handler + Leaflet Egypt 7-hub map
│               ├── i18n.js, theme.js, animations.js# AR/EN translation dictionary, dark mode, counter/tilt/reveal effects
│               └── portals/                        # Role portals: explore.js, provider.js, charity.js, admin.js, impact.js
└── tests/
    └── FoodBridge.Tests/
        ├── TestHelpers/TestDbContextFactory.cs     # Creates isolated EF Core InMemory FoodBridgeDbContext per test
        ├── FoodListingExpirationTests.cs           # Auto-expiry, min-kg validation, unverified provider block, pasted ImageUrl
        ├── ReservationConcurrencyTests.cs          # Request, accept+auto-reject, cancel revert, complete, 2h cutoff, unverified block, reminder dedup
        ├── ReviewServiceTests.cs                   # Completed-only review enforcement & duplicate review prevention
        ├── AdminModerationTests.cs                 # Verify org, self-suspend protection, suspend+audit, waste actions, audit enrichment
        ├── MaintenanceServiceTests.cs              # Toggle on/off, DB persistence & SignalR broadcast verification
        └── ReportingStatisticsTests.cs             # Platform stats accuracy (counts Completed donations only)
```

---

## 3. Request Lifecycle & Core Business Workflows

### End-to-End HTTP Request Pipeline
FoodBridge does **not** use a Repository layer; Application Services depend directly on `IApplicationDbContext` (implemented by `FoodBridgeDbContext`). Every HTTP request flows through the ASP.NET Core pipeline in this exact order:

```text
Browser / Swagger Client
  │  (HTTP Request + optional `Authorization: Bearer <JWT>`)
  ▼
1. Static Files (`UseDefaultFiles` → `UseStaticFiles`) — serves SPA HTML/CSS/JS/images directly
2. Routing & CORS (`UseRouting` → `UseCors("AllowAll")`)
3. Authentication (`UseAuthentication`) — validates HS256 JWT (or `?access_token=` on `/hubs/*`) & builds `HttpContext.User`
4. Authorization (`UseAuthorization`) — enforces `[Authorize]`, `Roles`, and `Policy = "VerifiedOnly"`
5. Custom Middleware (`MaintenanceModeMiddleware`) — blocks non-Admin `/api/*` requests with HTTP 503 if maintenance is active
6. Controller (`FoodBridge.Web/Controllers/*`) — Model Binding & DataAnnotations validation; extracts caller ID via `ICurrentUserService`
7. Application Service (`FoodBridge.Application/Services/*`) — executes domain rules, validations, concurrency checks & notifications
8. EF Core DbContext (`FoodBridgeDbContext`) — executes parameterized LINQ queries / `SaveChangesAsync()` against SQL Server
9. Optional Side Effects — `INotificationService` persists `Notification` + pushes `ReceiveNotification` via `IHubContext<NotificationHub>`
10. Controller Response — maps `Result<T>` to `200 OK` / `201 Created` / `400 BadRequest` / `401` / `403` / `404` JSON DTO (enums serialized as strings, nulls omitted)
```

### Major Business Module Workflows
1. **Organization Onboarding & Verification (`AuthService` + `AdminService`):**
   - `POST /api/auth/register-provider` or `register-charity` → creates `ApplicationUser` (`IsVerified = false`, `Status = Active`), assigns Identity role, logs email verification token, and sends a SignalR `New Verification Request` notification to all active Admins. Returns `AuthResponseDto` with **empty `Token`**.
   - Any login attempt before Admin approval hits `AuthService.LoginAsync` → verifies password first → detects `!user.IsVerified` → `AuthController` returns `403 Forbidden` with `isPendingVerification: true`.
   - Admin calls `POST /api/admin/users/{id}/verify?approve=true|false`:
     - `approve=true`: sets `IsVerified = true`, `Status = Active`, logs `ApproveVerification` audit entry, notifies user.
     - `approve=false`: sets `IsVerified = false`, `Status = Suspended`, logs `RejectVerification` audit entry, notifies user.
2. **Food Listing Creation, Discovery & Expiry (`FoodListingService` + `ListingExpirationHostedService`):**
   - Verified Provider submits listing via `POST /api/foodlistings` (`multipart/form-data`) or `POST /api/foodlistings/json` (protected by `[Authorize(Roles = "Provider", Policy = "VerifiedOnly")]`).
   - Service validates active & verified provider, quantity > 0, minimum practical threshold (`>= 1` for `kg`/`liter`), `PickupDeadline > UtcNow` and `> PreparationDate`, saves uploaded photo via `LocalFileStorageService` (or validates pasted `http(s)://` / `/uploads/` `ImageUrl`).
   - Discovery (`GET /api/foodlistings`) filters by status/category/providerType/date/searchTerm, sorts (`newest`, `deadline`, `quantity`), paginates, and enriches each card with the provider's non-reported average rating.
   - Every 1 minute, `ListingExpirationHostedService` scans `Available` listings past `PickupDeadline`, flips them to `Expired`, and notifies each provider.
3. **Reservation Lifecycle & Concurrency (`ReservationService` + `PickupReminderHostedService`):**
   - Verified Charity calls `POST /api/reservations/request` (`Policy = "VerifiedOnly"`). Service blocks suspended/unverified charities, self-reserving, non-available/expired listings, and duplicate active requests by the same charity; creates a `Pending` reservation and notifies the Provider.
   - Provider calls `POST /api/reservations/{id}/accept` with `PickupDateTime` (must be `<= PickupDeadline`) and `ConfirmedLocation`. Listing transitions to `Reserved`, reservation becomes `Accepted`, **all other `Pending` requests for the same listing are automatically set to `Rejected`** with notifications, and `RowVersion` guards against concurrent conflicts.
   - Provider calls `POST /api/reservations/{id}/ready-for-pickup` (`Accepted` → `ReadyForPickup`).
   - Charity calls `POST /api/reservations/{id}/complete` (`Accepted`/`ReadyForPickup` → `Completed`, listing → `Completed`), or `POST /api/reservations/{id}/cancel` (rejected if accepted pickup is `< 2 hours` away; otherwise reverts listing to `Available`), or `POST /api/reservations/{id}/report-problem` (`ProblemReported` for Admin dispute resolution).
   - Every 2 minutes, `PickupReminderHostedService` finds `Accepted`/`ReadyForPickup` pickups within the next 2 hours and sends a one-time deduplicated reminder to both Charity and Provider.
4. **Mutual Reviews (`ReviewService`):**
   - After `Completed`, either the Charity or Provider calls `POST /api/reviews`. Service verifies party membership, `Completed` status, rating 1–5, and no existing review for `(ReservationId, ReviewerId)` (backed by unique DB index), saves review, and notifies the reviewee.
5. **Admin Governance, Waste Moderation & Maintenance (`AdminService` + `MaintenanceService`):**
   - Admin inspects dashboard KPIs, pending verifications, locked/suspended users, reported listings/reviews, pickup disputes, and expired food waste.
   - Every admin mutation writes a structured `AuditLog` entry (enriched on read with admin email/role and resolved target name/type).
   - `POST /api/admin/maintenance/toggle` updates `SystemSettings["MaintenanceMode"]`, logs an audit entry, updates in-memory singleton state, and broadcasts `MaintenanceModeChanged` to all SignalR clients.

---

## 4. Database, Models & `Program.cs` Setup

### Database & DbContext
- **DbContext Class:** `FoodBridgeDbContext` (`src/FoodBridge.Infrastructure/Data/FoodBridgeDbContext.cs`), inheriting from `IdentityDbContext<ApplicationUser, IdentityRole, string>` and implementing `IApplicationDbContext`.
- **Database Provider:** SQL Server via `Microsoft.EntityFrameworkCore.SqlServer` (`10.0.13`); tests use `Microsoft.EntityFrameworkCore.InMemory`.
- **Migrations Status:** There is **no `Migrations/` folder** in the repository. Instead, `Program.cs` calls `DbInitializer.SeedAsync()` on startup, which runs `await context.Database.EnsureCreatedAsync();` (plus an idempotent `CREATE TABLE [SystemSettings]` SQL check) to provision all tables automatically on first launch. A full SQL reference script is also provided at `database/FoodBridgeDb.sql`.

### Core Entities, Keys & Relationships
| Table / Entity | Primary Key | Key Columns & Constraints | Relationships & Delete Behavior |
|---|---|---|---|
| `AspNetUsers` (`ApplicationUser`) | `Id` (`string` GUID) | Inherits `IdentityUser` (`Email`, `PasswordHash`, `AccessFailedCount`, `LockoutEnd`, etc.) + `FullName` (150), `OrganizationName` (200), `OrganizationAddress` (300), `UserType`, `SpecificType` (100), `TargetCommunityDescription` (1000), `IsVerified`, `Status`, `CreatedAt` | 1-to-Many with `FoodListings`, `Reservations`, `ReviewsGiven`, `ReviewsReceived`, `Notifications`, `AuditLogs` |
| `FoodListings` (`FoodListing`) | `Id` (`int`) | `ProviderId` (FK), `FoodName` (150), `Description` (1000), `FoodCategory` (enum), `Quantity` (`decimal(18,2)`), `UnitOfMeasurement` (50), `PreparationDate`, `PickupDeadline`, `PickupAddress` (250), `StorageConditions` (200), `Allergens` (250), `ImageUrl` (500), `Status`, `IsReported`, `ReportReason`, **`RowVersion` (`IsRowVersion()`)**; indexes on `Status`, `FoodCategory`, `PickupDeadline` | Many-to-1 → `ApplicationUser` (`ProviderId`, `Restrict`); 1-to-Many → `Reservations` |
| `Reservations` (`Reservation`) | `Id` (`int`) | `FoodListingId` (FK), `CharityId` (FK), `RequestDate`, `PickupDateTime`, `ConfirmedLocation` (250), `Status`, `CancellationReason` (500), `ProblemDescription` (1000), `CompletedAt`, **`RowVersion` (`IsRowVersion()`)**; indexes on `Status`, `FoodListingId`, `CharityId` | Many-to-1 → `FoodListing` (`Restrict`); Many-to-1 → `ApplicationUser` (`CharityId`, `Restrict`); 1-to-Many → `Reviews` |
| `Reviews` (`Review`) | `Id` (`int`) | `ReservationId` (FK), `ReviewerId` (FK), `RevieweeId` (FK), `Rating` (1–5), `Comment` (1000), `IsReported`, `ReportReason` (500), `CreatedAt`; **Unique Index on `(ReservationId, ReviewerId)`** | Many-to-1 → `Reservation` (`Cascade`); Many-to-1 → `Reviewer` & `Reviewee` (`Restrict`) |
| `Notifications` (`Notification`) | `Id` (`int`) | `UserId` (FK), `Title` (200), `Message` (1000), `IsRead`, `RelatedEntityId` (100), `CreatedAt`; composite index on `(UserId, IsRead)` | Many-to-1 → `ApplicationUser` (`Cascade`) |
| `AuditLogs` (`AuditLog`) | `Id` (`int`) | `AdminId` (FK), `Action` (100), `TargetEntity` (100), `TargetId` (100), `Details` (2000), `Timestamp`; index on `Timestamp` | Many-to-1 → `ApplicationUser` (`Restrict`) |
| `SystemSettings` (`SystemSetting`) | `Key` (`string`, max 100) | `Value` (4000, stores JSON e.g. `MaintenanceMode`), `UpdatedAt`, `UpdatedBy` | Standalone key-value configuration table |

### Seeded Development Data (`DbInitializer.cs`)
On first startup, `DbInitializer.SeedAsync()` seeds **3 Identity Roles** (`Admin`, `Provider`, `Charity`), **10 test accounts** (listed below), **15 food listings** spanning all 8 `FoodCategory` values and statuses (`Available`, `Reserved`, `Completed`, `Expired`), **9 reservations** across all lifecycle states (including a `ProblemReported` dispute), **5 mutual reviews**, **8 notifications**, and **4 audit logs**.

#### Pre-Seeded Development Test Accounts
| Role | Email | Password | Organization | Status / Verification |
|---|---|---|---|---|
| **Admin** | `admin@foodbridge.com` | `Admin@123456` | FoodBridge Platform Ops | Active · Verified |
| **Provider** | `chef.mario@bellaitalia.com` | `Provider@123` | Bella Italia Ristorante | Active · Verified |
| **Provider** | `sarah@lebreadcraft.com` | `Provider@123` | Artisan Bread & Pastry Co. | Active · Verified |
| **Provider** | `alex.catering@mediterranean.com` | `Provider@123` | Mediterranean Coast Catering | Active · Verified |
| **Provider** | `banquets@grandpalace.com` | `Provider@123` | Grand Palace Hotel & Banquets | Active · **Unverified (Pending)** |
| **Provider** | `suspended.kitchen@test.com` | `Provider@123` | Downtown Express Kitchen | **Suspended** · Unverified |
| **Charity** | `coordinator@hopefoodbank.org` | `Charity@123` | Hope Community Food Bank | Active · Verified |
| **Charity** | `shelter@stjude-care.org` | `Charity@123` | St. Jude Family Shelter | Active · Verified |
| **Charity** | `giza.relief@charities.org` | `Charity@123` | Giza Community Kitchen & Relief | Active · Verified |
| **Charity** | `youth@alnoor-foundation.org` | `Charity@123` | Al-Noor Refugee Relief | Active · **Unverified (Pending)** |

### `Program.cs` & `DependencyInjection.cs` Registrations
- **DI Services (`AddInfrastructureServices` + `Program.cs`):**
  - **DbContext:** `FoodBridgeDbContext` (Scoped) + `IApplicationDbContext` (Scoped).
  - **ASP.NET Core Identity:** `ApplicationUser` + `IdentityRole`, password policy (digit + non-alphanumeric + length ≥ 6, upper/lower optional), unique email, lockout (`10` max failed attempts, `15` min lockout window).
  - **Singletons:** `IJwtTokenGenerator` (`JwtTokenGenerator`), `IEmailSenderService` (`EmailSenderService`), `IMaintenanceService` (`MaintenanceService`).
  - **Scoped Services:** `ICurrentUserService`, `IFileStorageService`, `INotificationService`, `IAuthService`, `IFoodListingService`, `IReservationService`, `IReviewService`, `IAdminService`, `IReportingService`.
  - **Hosted Workers:** `ListingExpirationHostedService`, `PickupReminderHostedService`.
  - **JSON Options:** `JsonStringEnumConverter` (enums serialized as strings) + `JsonIgnoreCondition.WhenWritingNull`.
- **Authorization Policies:** `RequireAdmin`, `RequireProvider`, `RequireCharity`, and `VerifiedOnly` (`RequireClaim("isVerified", "true")`).
- **CORS (`"AllowAll"`):** `SetIsOriginAllowed(_ => true).AllowAnyMethod().AllowAnyHeader().AllowCredentials()` (required for SignalR + cross-origin dev tools).
- **Swagger:** Enabled unconditionally (`app.UseSwagger()` + `app.UseSwaggerUI()` at `/swagger`), configured with HTTP Bearer JWT security definition (`Name = "Authorization"`, `Type = SecuritySchemeType.Http`, `Scheme = "bearer"`).
- **Exact Middleware Execution Order in `Program.cs`:**
  1. Startup scope: `DbInitializer.SeedAsync(...)` + `maintenanceService.InitializeAsync()`
  2. `UseSwagger()` & `UseSwaggerUI()` (`/swagger`)
  3. `UseDefaultFiles()` & `UseStaticFiles()` (`wwwroot/`)
  4. `UseRouting()`
  5. `UseCors("AllowAll")`
  6. `UseAuthentication()`
  7. `UseAuthorization()`
  8. `UseMiddleware<MaintenanceModeMiddleware>()` *(runs AFTER Auth so `context.User.IsInRole("Admin")` is populated!)*
  9. `MapHub<NotificationHub>("/hubs/notifications")`
  10. `MapControllers()`
  11. `MapFallbackToFile("index.html")`

### Required `appsettings.json` Configuration Keys
*(Only key names are shown; configure environment-specific values in `appsettings.json`, User Secrets, or Environment Variables.)*
- `ConnectionStrings:DefaultConnection` — SQL Server connection string (defaults to `(localdb)\MSSQLLocalDB`, DB `FoodBridgeDb`).
- `JwtSettings:Secret` — Symmetric HMAC-SHA256 signing key (must be ≥ 32 characters).
- `JwtSettings:Issuer` — Expected JWT `iss` claim (default `"FoodBridge"`).
- `JwtSettings:Audience` — Expected JWT `aud` claim (default `"FoodBridgeApp"`).
- `JwtSettings:ExpiryDays` — Access token lifetime in days (default `7`).
- `Logging:LogLevel:Default`, `Logging:LogLevel:Microsoft.AspNetCore`, `Logging:LogLevel:Microsoft.EntityFrameworkCore.Database.Command`
- `AllowedHosts`

---

## 5. Authentication, Login & Token Mechanics

### Exact Files Involved
- **Token Generation:** `src/FoodBridge.Infrastructure/Services/JwtTokenGenerator.cs` (`IJwtTokenGenerator`)
- **Auth Business Logic:** `src/FoodBridge.Application/Services/Implementations/AuthService.cs` (`IAuthService`)
- **Auth HTTP Endpoints:** `src/FoodBridge.Web/Controllers/AuthController.cs`
- **JWT & Policy Configuration:** `src/FoodBridge.Web/Program.cs` (lines 38–84)
- **Claims Reader:** `src/FoodBridge.Web/Services/CurrentUserService.cs`
- **Identity Lockout & Password Rules:** `src/FoodBridge.Infrastructure/DependencyInjection.cs` (lines 28–43)
- **SignalR Token Extraction:** `Program.cs` (`JwtBearerEvents.OnMessageReceived` reads `?access_token=` for `/hubs/*`) & `NotificationHub.cs`
- **Frontend Auth & Session Handling:** `src/FoodBridge.Web/wwwroot/js/auth.js`, `config.js`, `signalr-client.js`

### Token Generation, Claims & Storage
- **Signing Algorithm:** Symmetric **HMAC-SHA256 (`HS256`)** using `JwtSettings:Secret`.
- **Embedded JWT Claims (`JwtTokenGenerator.GenerateToken`):**
  - Standard: `sub` (`user.Id`), `email` (`user.Email`), `jti` (unique GUID), `exp` (`UtcNow.AddDays(ExpiryDays)`), `iss`, `aud`.
  - Custom: `userId`, `fullName`, `organizationName`, `userType`, `isVerified` (`"true"` / `"false"`), `status` (`"Active"` / `"Suspended"`).
  - Roles: `ClaimTypes.Role` (`"Admin"`, `"Provider"`, or `"Charity"`).
- **Client Storage & Logout:** The SPA stores the `AuthResponseDto` object (including `token`) in `localStorage.getItem('foodbridge_user')` and attaches `Authorization: Bearer <token>` on API calls (and `?access_token=<token>` on SignalR connections). Logout (`logout()` in `auth.js`) is client-side: it clears `localStorage['foodbridge_user']`, resets UI state, and stops the SignalR connection.
- **Refresh Tokens:** **Not implemented.** FoodBridge uses stateless JWT Access Tokens valid for `JwtSettings:ExpiryDays` (default 7 days). When a token expires (`ClockSkew = TimeSpan.Zero`), API calls return `401 Unauthorized` and the user signs in again to obtain a fresh JWT.

### Login Gate & Brute-Force Protection Flow (`AuthService.LoginAsync` + `AuthController.Login`)
1. Look up user by email (`_userManager.FindByEmailAsync`).
2. **Suspension Check:** If `user.Status == UserStatus.Suspended`, pulls latest suspension reason from `AuditLogs` / `Notifications` and returns `403 Forbidden` with `isSuspended: true`.
3. **Lockout Check:** If `_userManager.IsLockedOutAsync(user)` is true, returns remaining lockout minutes (`401`).
4. **Password Check:** Calls `_userManager.CheckPasswordAsync`. On failure, increments failed count (`AccessFailedAsync`). Upon hitting **10 failures**, Identity locks the account for **15 minutes** and `AuthService` writes an `AutoSecuritySuspension` entry to `AuditLogs`.
5. **Verification Gate:** On valid password, resets failed count, then checks `if (!user.IsVerified && user.UserType != UserType.Administrator)` → returns `403 Forbidden` with `isPendingVerification: true` (no token issued).
6. **Maintenance Gate (`AuthController.Login`):** If `MaintenanceService.IsActive` and role is not `"Admin"`, returns `503 Service Unavailable`.
7. **Success:** Issues HS256 JWT and returns `200 OK` with `AuthResponseDto`.

### Where `[Authorize]`, Roles & Policies Are Enforced
- **`AdminController`:** Class-level `[Authorize(Roles = "Admin")]` (only `GET /api/admin/maintenance/status` overrides with `[AllowAnonymous]`).
- **`FoodListingsController`:** `[Authorize]` on discover/get/report; `[Authorize(Roles = "Provider,Admin")]` on `provider/my-listings` & `unavailable`; **`[Authorize(Roles = "Provider", Policy = "VerifiedOnly")]`** on create (`POST`, `POST json`) and update (`PUT`).
- **`ReservationsController`:** Class-level `[Authorize]`; **`[Authorize(Roles = "Charity", Policy = "VerifiedOnly")]`** on `POST request`; `[Authorize(Roles = "Provider")]` on `accept`/`reject`/`ready-for-pickup`; `[Authorize(Roles = "Charity")]` on `complete`/`cancel`/`report-problem`; `[Authorize(Roles = "Provider,Admin")]` & `[Authorize(Roles = "Charity,Admin")]` on list endpoints.
- **`ReviewsController`:** `[Authorize]` on submit, reservation reviews, and report; public `GET provider/{providerId}`.
- **`NotificationsController`:** Class-level `[Authorize]`.
- **`ReportsController`:** Public `GET platform`; `[Authorize(Roles = "Provider,Admin")]` and `[Authorize(Roles = "Charity,Admin")]` on role-specific stats & histories.
- **`AuthController`:** Public registration/login/password-reset/email endpoints; `[Authorize]` on `GET/PUT profile`.

---

## 6. Complete Endpoints & DTOs Reference

*(All controllers use `[Route("api/[controller]")]`. Enums accept/return string names.)*

### 1. `AuthController` (`/api/auth`)
| Method | Route | Auth / Role | Request DTO / Params | Response DTO / Shape |
|---|---|---|---|---|
| `POST` | `/api/auth/register-provider` | Public | `RegisterProviderDto` | `AuthResponseDto` (`token: ""`, `isVerified: false`) |
| `POST` | `/api/auth/register-charity` | Public | `RegisterCharityDto` | `AuthResponseDto` (`token: ""`, `isVerified: false`) |
| `POST` | `/api/auth/login` | Public | `LoginDto` | `AuthResponseDto` (200) · `403` pending/suspended · `503` maintenance |
| `POST` | `/api/auth/verify-email` | Public | `VerifyEmailDto` | `{ message }` |
| `POST` | `/api/auth/resend-verification` | Public | `ForgotPasswordDto` | `{ message }` |
| `POST` | `/api/auth/forgot-password` | Public | `ForgotPasswordDto` | `{ message }` |
| `POST` | `/api/auth/reset-password` | Public | `ResetPasswordDto` | `{ message }` |
| `GET` | `/api/auth/profile` | `[Authorize]` | — | `UserProfileDto` |
| `PUT` | `/api/auth/profile` | `[Authorize]` | `UpdateProfileDto` | `UserProfileDto` |
| `GET` | `/api/auth/recent-emails` | Public (Dev) | — | `IEnumerable<EmailLogRecord>` |

### 2. `FoodListingsController` (`/api/foodlistings`)
| Method | Route | Auth / Role | Request DTO / Params | Response DTO / Shape |
|---|---|---|---|---|
| `GET` | `/api/foodlistings` | `[Authorize]` | Query: `FoodListingFilterDto` | `PagedResult<FoodListingDto>` |
| `GET` | `/api/foodlistings/{id}` | `[Authorize]` | Route: `int id` | `FoodListingDto` |
| `GET` | `/api/foodlistings/provider/my-listings` | `Provider,Admin` | Query: `status?` | `List<FoodListingDto>` |
| `POST` | `/api/foodlistings` | `Provider` + `VerifiedOnly` | `multipart/form-data`: `CreateFoodListingDto` + `IFormFile? image` | `201 Created` `FoodListingDto` |
| `POST` | `/api/foodlistings/json` | `Provider` + `VerifiedOnly` | `CreateFoodListingDto` (supports optional `imageUrl`) | `201 Created` `FoodListingDto` |
| `PUT` | `/api/foodlistings/{id}` | `Provider` + `VerifiedOnly` | `UpdateFoodListingDto` (with optional `rowVersion`) | `FoodListingDto` |
| `PATCH` | `/api/foodlistings/{id}/unavailable` | `Provider,Admin` | Route: `int id` | `{ message }` |
| `POST` | `/api/foodlistings/{id}/report` | `[Authorize]` | `ModerationActionDto` | `{ message }` |

### 3. `ReservationsController` (`/api/reservations`)
| Method | Route | Auth / Role | Request DTO / Params | Response DTO / Shape |
|---|---|---|---|---|
| `POST` | `/api/reservations/request` | `Charity` + `VerifiedOnly` | `CreateReservationRequestDto` (`foodListingId`) | `201 Created` `ReservationDto` |
| `GET` | `/api/reservations/{id}` | `[Authorize]` | Route: `int id` | `ReservationDto` |
| `GET` | `/api/reservations/provider/incoming` | `Provider,Admin` | Query: `status?` | `List<ReservationDto>` |
| `GET` | `/api/reservations/charity/my-reservations` | `Charity,Admin` | Query: `status?` | `List<ReservationDto>` |
| `POST` | `/api/reservations/{id}/accept` | `Provider` | `AcceptReservationDto` (`pickupDateTime`, `confirmedLocation`) | `ReservationDto` |
| `POST` | `/api/reservations/{id}/reject` | `Provider` | `RejectReservationDto` (`reason`) | `ReservationDto` |
| `POST` | `/api/reservations/{id}/ready-for-pickup` | `Provider` | Route: `int id` | `ReservationDto` |
| `POST` | `/api/reservations/{id}/complete` | `Charity` | Route: `int id` | `ReservationDto` |
| `POST` | `/api/reservations/{id}/cancel` | `Charity` | `CancelReservationDto` (`reason`) | `ReservationDto` |
| `POST` | `/api/reservations/{id}/report-problem` | `Charity` | `ReportProblemDto` (`problemDescription`) | `ReservationDto` |

### 4. `ReviewsController` (`/api/reviews`)
| Method | Route | Auth / Role | Request DTO / Params | Response DTO / Shape |
|---|---|---|---|---|
| `POST` | `/api/reviews` | `[Authorize]` | `CreateReviewDto` (`reservationId`, `rating`, `comment?`) | `ReviewDto` |
| `GET` | `/api/reviews/provider/{providerId}` | Public | Route: `string providerId` | `ProviderReviewsSummaryDto` |
| `GET` | `/api/reviews/reservation/{reservationId}` | `[Authorize]` | Route: `int reservationId` | `List<ReviewDto>` |
| `POST` | `/api/reviews/{id}/report` | `[Authorize]` | `ModerationActionDto` (`reason`) | `{ message }` |

### 5. `NotificationsController` (`/api/notifications`)
| Method | Route | Auth / Role | Request DTO / Params | Response DTO / Shape |
|---|---|---|---|---|
| `GET` | `/api/notifications` | `[Authorize]` | — | `List<NotificationDto>` (latest 50) |
| `GET` | `/api/notifications/unread-count` | `[Authorize]` | — | `{ count }` |
| `PATCH` | `/api/notifications/{id}/read` | `[Authorize]` | Route: `int id` | `{ message }` |
| `POST` | `/api/notifications/mark-all-read` | `[Authorize]` | — | `{ message }` |

### 6. `ReportsController` (`/api/reports`)
| Method | Route | Auth / Role | Request DTO / Params | Response DTO / Shape |
|---|---|---|---|---|
| `GET` | `/api/reports/platform` | Public | — | `PlatformWideStatsDto` |
| `GET` | `/api/reports/provider` | `Provider,Admin` | Query: `providerId?` | `ProviderStatsDto` |
| `GET` | `/api/reports/charity` | `Charity,Admin` | Query: `charityId?` | `CharityStatsDto` |
| `POST` | `/api/reports/provider/history` | `Provider,Admin` | `DonationHistoryFilterDto` + Query `providerId?` | `List<FoodListingDto>` |
| `POST` | `/api/reports/charity/history` | `Charity,Admin` | `DonationHistoryFilterDto` + Query `charityId?` | `List<ReservationDto>` |

### 7. `AdminController` (`/api/admin` — Class-level `[Authorize(Roles = "Admin")]`)
| Method | Route | Auth / Role | Request DTO / Params | Response DTO / Shape |
|---|---|---|---|---|
| `GET` | `/api/admin/dashboard` | `Admin` | — | `AdminDashboardStatsDto` |
| `GET` | `/api/admin/users` | `Admin` | Query: `AdminUserFilterDto` | `List<AdminUserListItemDto>` |
| `POST` | `/api/admin/create-admin` | `Admin` | `CreateAdminDto` | `AdminUserListItemDto` |
| `POST` | `/api/admin/users/{id}/verify` | `Admin` | Query: `approve=true\|false` | `{ message }` |
| `POST` | `/api/admin/users/{id}/status` | `Admin` | Query: `suspend=true\|false`, `reason?` | `{ message }` |
| `GET` | `/api/admin/reported-listings` | `Admin` | — | `List<FoodListingDto>` |
| `GET` | `/api/admin/reported-reviews` | `Admin` | — | `List<ReviewDto>` |
| `GET` | `/api/admin/problem-reports` | `Admin` | — | `List<ReservationDto>` |
| `GET` | `/api/admin/expired-listings` | `Admin` | — | `List<FoodListingDto>` |
| `POST` | `/api/admin/listings/{id}/waste-action` | `Admin` | `ExpiredListingActionDto` (`actionType`, `notes`) | `{ message }` |
| `POST` | `/api/admin/listings/{id}/remove` | `Admin` | `ModerationActionDto` (`reason`) | `{ message }` |
| `POST` | `/api/admin/reviews/{id}/remove` | `Admin` | `ModerationActionDto` (`reason`) | `{ message }` |
| `POST` | `/api/admin/problems/{id}/resolve` | `Admin` | `ModerationActionDto` (`reason`) | `{ message }` |
| `GET` | `/api/admin/audit-logs` | `Admin` | Query: `take=100` | `List<AuditLogDto>` |
| `GET` | `/api/admin/maintenance/status` | `[AllowAnonymous]` | — | `MaintenanceModeStatusDto` |
| `POST` | `/api/admin/maintenance/toggle` | `Admin` | `ToggleMaintenanceModeDto` | `MaintenanceModeStatusDto` |

### Real-Time Hub Endpoint
- **SignalR Hub:** `/hubs/notifications` (`NotificationHub`)
  - Client-to-Server method: `JoinUserGroup(string userId)` (also auto-joined on connect via JWT `NameIdentifier`/`userId` claim or `?userId=`).
  - Server-to-Client events: `ReceiveNotification(NotificationDto)` and `MaintenanceModeChanged(MaintenanceModeStatusDto)`.

---

## 7. Local Run & Hands-On Testing Playbook

### Prerequisites & Startup Steps
1. **Verify Prerequisites:**
   - .NET 10 SDK (`dotnet --version`)
   - SQL Server LocalDB (`sqllocaldb info`) — start it if stopped:
     ```powershell
     sqllocaldb start MSSQLLocalDB
     ```
2. **Verify Connection String:**
   - Check `ConnectionStrings:DefaultConnection` in `src/FoodBridge.Web/appsettings.json` (defaults to `Server=(localdb)\MSSQLLocalDB;Database=FoodBridgeDb;Trusted_Connection=True;MultipleActiveResultSets=true;TrustServerCertificate=True`).
3. **Database Provisioning (No `update-database` Needed):**
   - `DbInitializer.SeedAsync()` runs `EnsureCreatedAsync()` automatically on first launch and seeds all 10 demo accounts and sample data.
   - *(Optional — only if you want to adopt EF Core Migrations later: `dotnet ef migrations add InitialCreate --project src/FoodBridge.Infrastructure --startup-project src/FoodBridge.Web` followed by `dotnet ef database update --project src/FoodBridge.Infrastructure --startup-project src/FoodBridge.Web`.)*
4. **Build & Run Unit Tests (22/22):**
   ```powershell
   dotnet test FoodBridge.slnx
   ```
5. **Run the Startup Project (`FoodBridge.Web`):**
   ```powershell
   dotnet run --project src/FoodBridge.Web/FoodBridge.Web.csproj
   ```
   - **Frontend Web UI (HTTP):** `http://localhost:5258`
   - **Swagger UI (HTTP):** `http://localhost:5258/swagger`
   - **HTTPS profile (optional):** `dotnet run --project src/FoodBridge.Web/FoodBridge.Web.csproj --launch-profile https` → `https://localhost:7126` & `https://localhost:7126/swagger`
   - **To run the live E2E PowerShell script (`run_comprehensive_tests.ps1`):** start the server on port `5000` (`dotnet run --project src/FoodBridge.Web --urls http://localhost:5000`), then run `.\run_comprehensive_tests.ps1` in a second terminal.

### Step-by-Step Testing Flow in Swagger (`http://localhost:5258/swagger`)
1. **Step 1 — Sign In & Copy JWT Token:**
   - Expand `POST /api/auth/login` → click **Try it out** → use a seeded verified account:
     ```json
     {
       "email": "admin@foodbridge.com",
       "password": "Admin@123456"
     }
     ```
   - Copy the `token` string from the `200 OK` response (without quotes).
2. **Step 2 — Authorize Swagger UI:**
   - Click the green **Authorize** button at the top-right of Swagger UI.
   - Paste **ONLY the raw JWT token** (do **NOT** prefix with `Bearer `—Swagger uses `SecuritySchemeType.Http` with `Scheme = "bearer"` and automatically prepends `Bearer ` to the `Authorization` header).
   - Click **Authorize** → **Close**.
3. **Step 3 — Refresh Token Note:**
   - Refresh Tokens are **not implemented** in FoodBridge. To switch roles (e.g., from `Admin` to `Provider` or `Charity`) or obtain a new token after expiry, call `POST /api/auth/login` with the target role's credentials and paste the new raw JWT into Swagger's **Authorize** dialog.
4. **Step 4 — Recommended 5-Endpoint End-to-End Verification Sequence:**
   1. **Verify Unverified Block (`POST /api/auth/login`):** Try `youth@alnoor-foundation.org` / `Charity@123` → confirm `403 Forbidden` with `"isPendingVerification": true`.
   2. **Admin Approval (`POST /api/admin/users/{id}/verify?approve=true`):** While authorized as `Admin`, call `GET /api/admin/users?isVerified=false&status=1`, copy a pending user's `id`, and approve them (or inspect `GET /api/admin/dashboard` & `GET /api/admin/audit-logs`).
   3. **Provider Publishes Surplus (`POST /api/foodlistings/json`):** Re-login & authorize as `chef.mario@bellaitalia.com` / `Provider@123`, then post:
      ```json
      {
        "foodName": "Fresh Pasta Trays",
        "description": "Prepared today in sealed catering containers",
        "foodCategory": "CookedMeals",
        "quantity": 25,
        "unitOfMeasurement": "portions",
        "preparationDate": "2026-12-17T10:00:00Z",
        "pickupDeadline": "2026-12-20T22:00:00Z",
        "pickupAddress": "42 Nile Corniche, Zamalek, Cairo",
        "storageConditions": "Refrigerated (0-4C)",
        "allergens": "Gluten, Dairy"
      }
      ```
      Note the returned listing `id`.
   4. **Charity Requests & Provider Accepts (`POST /api/reservations/request` → `POST /api/reservations/{id}/accept`):**
      - Re-login as `coordinator@hopefoodbank.org` / `Charity@123`, call `POST /api/reservations/request` with `{ "foodListingId": <id> }` → returns `Pending` reservation `id`.
      - Re-login as `chef.mario@bellaitalia.com`, call `POST /api/reservations/{id}/accept` with `{ "pickupDateTime": "<future UTC before deadline>", "confirmedLocation": "Rear Kitchen Gate" }` → listing becomes `Reserved`.
   5. **Complete, Review & Verify Impact (`POST /api/reservations/{id}/complete` → `POST /api/reviews` → `GET /api/reports/platform`):**
      - Re-login as `coordinator@hopefoodbank.org`, call `POST /api/reservations/{id}/complete`, then submit `POST /api/reviews` with `{ "reservationId": <id>, "rating": 5, "comment": "Excellent quality and smooth handoff!" }`, and finally call `GET /api/reports/platform` to see the updated redistributed totals.

### Common Troubleshooting Gotchas
- **Double `Bearer Bearer <token>` in Swagger:** Because `Program.cs` registers `SecuritySchemeType.Http` (`Scheme = "bearer"`), typing `Bearer ` inside Swagger's Authorize box causes `401 Unauthorized`. Paste the raw JWT string only. (In Postman/`curl`/JS `fetch`, DO include `Bearer <token>`.)
- **HTTP 403 `isPendingVerification: true` on Newly Registered Accounts:** By design, new Charities and Providers cannot log in until an Admin approves them via the Admin Suite or `POST /api/admin/users/{id}/verify?approve=true`.
- **SQL LocalDB Connection Timeout on First Run:** Run `sqllocaldb start MSSQLLocalDB` before `dotnet run` if LocalDB has gone idle.
- **`PickupDeadline` Validation Errors:** Both `PreparationDate` and `PickupDeadline` are compared against `DateTime.UtcNow`; ensure `pickupDeadline` is in the future (UTC) and strictly after `preparationDate`, and use `quantity >= 1` when `unitOfMeasurement` is `kg` or `liter`.
- **Browser Showing Old JS After Code Edits:** Hard-refresh the browser (`Ctrl + F5`) so cached static scripts in `wwwroot/js/` reload cleanly.
- **Port Conflict or Running `run_comprehensive_tests.ps1`:** Default `launchSettings.json` uses port `5258`, whereas `run_comprehensive_tests.ps1` expects `http://localhost:5000`; pass `--urls http://localhost:5000` when running that script.
