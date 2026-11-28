# IPO Insight UI/UX Structure

Neutral product structure for a professional Indian IPO analytics platform.

This document defines layout, hierarchy, reusable components, responsive behavior, and dynamic data contracts. It intentionally does not define colors, typography, shadows, gradients, corner radii, icon style, or final visual styling.

## Design Principles

- Accuracy-first presentation: never display invented IPO values.
- Every market value has a value, source, timestamp, and freshness state.
- Unknown values use an explicit unavailable state.
- Desktop and mobile are separate layout frames built from the same components.
- Repeated IPO information uses one reusable IPO card structure.
- Placeholder content is labeled `PLACEHOLDER DATA` and must not be treated as production data.

## Frame Organization

### Desktop Frames

1. `Desktop / Dashboard`
2. `Desktop / Live IPOs`
3. `Desktop / IPO Details`
4. `Desktop / Allotment Predictor`
5. `Desktop / Profit Calculator`
6. `Desktop / IPO Calendar`
7. `Desktop / Watchlist`
8. `Desktop / Component Library`

### Mobile Frames

1. `Mobile / Dashboard`
2. `Mobile / Live IPOs`
3. `Mobile / IPO Details`
4. `Mobile / Allotment Predictor`
5. `Mobile / Profit Calculator`
6. `Mobile / IPO Calendar`
7. `Mobile / Watchlist`

Each frame should use Auto Layout. Keep page-level layout, content sections, and reusable components as separate nested groups.

## Shared Application Shell

### Navbar

- IPO Insight logo/name
- Desktop navigation:
  - Dashboard
  - Live IPOs
  - IPO Calendar
  - Allotment Predictor
  - Profit Calculator
  - Watchlist
- Global IPO/company search field
- Optional theme control
- Mobile: logo, search trigger, hamburger/menu button
- Active navigation state

### Footer

- IPO Insight logo/name
- Product navigation links
- Legal and disclaimer links
- Data-source note
- Copyright placeholder

### Global States

- Loading skeleton
- Empty state
- Data unavailable state
- Backend unavailable state
- Provider failure state
- Stale data state
- Conflict state
- Retry action
- Demo/placeholder data label

## Reusable Components

### Navigation Components

- `Navbar`
- `MobileMenu`
- `Footer`
- `SearchBar`
- `Breadcrumbs`

### Control Components

- `PrimaryButton`
- `SecondaryButton`
- `IconButton`
- `InputField`
- `Dropdown`
- `DateControl`
- `FilterButton`
- `FilterGroup`
- `SortControl`
- `Tabs`
- `Toggle`

### IPO Components

- `IpoCard`
- `IpoStatusBadge`
- `IpoTypeBadge`
- `SummaryCard`
- `ProbabilityIndicator`
- `SubscriptionMetric`
- `GmpMetric`
- `RiskIndicator`
- `PredictionMetric`
- `SourceFreshnessLabel`
- `IpoTimeline`
- `ImportantDates`
- `DisclaimerBox`
- `PlaceholderDataLabel`

### Data Visualization Components

- `ProbabilityVisualization`
- `SubscriptionBreakdown`
- `GmpHistoryChart`
- `SubscriptionHistoryChart`
- `ScoreBreakdown`
- `MetricComparisonTable`

### Calculator Components

- `CalculatorForm`
- `CalculatorResultCard`
- `AssumptionsPanel`
- `ConfidenceIndicator`
- `CalculationDisclaimer`

## Dynamic IPO Data Contract

Every IPO card and detail view must be designed against these dynamic fields, not a named IPO:

```text
companyName
symbol
ipoType
status
priceBand
issuePrice
lotSize
issueSize
openDate
closeDate
allotmentDate
listingDate
gmp
gmpPercentage
retailSubscription
niiSubscription
qibSubscription
totalSubscription
allotmentProbability
expectedListingPrice
expectedProfit
expectedReturn
riskScore
```

Supporting metadata fields:

```text
source
sourceUrl
timestamp
freshness
confidence
isDemo
availabilityMessage
```

## IPO Card Structure

Use the same `IpoCard` component on Dashboard, Live IPOs, Watchlist, and recommendation lists.

1. Card header
   - Company name
   - Symbol
   - IPO type
   - IPO status
2. Offering summary
   - Price band
   - Lot size
   - Issue size
   - Opening date
   - Closing date
3. Market indicators
   - GMP
   - GMP percentage
   - Source freshness label
4. Subscription metrics
   - Retail subscription
   - NII subscription
   - QIB subscription
   - Total subscription
5. Estimate metrics
   - Estimated allotment probability
   - Expected listing price
   - Estimated profit per lot
   - Expected return percentage
6. Risk area
   - Risk indicator
   - Confidence indicator where available
7. Actions
   - View Analysis
   - Watchlist control

When a field is unavailable, preserve the layout slot and show the unavailable state. Never substitute zero or a fabricated value.

## 1. Dashboard

Frame: `Desktop / Dashboard`

1. Shared navbar
2. Hero section
   - Product name
   - Product purpose statement
   - Primary action: Explore Live IPOs
   - Secondary action: Open Calculator
   - Verification/data integrity note
3. Market overview section
   - Market date/time slot
   - Data freshness summary
   - Market status slot
4. Summary cards row
   - Live IPOs
   - Open IPOs
   - Upcoming IPOs
   - High Chance IPOs
   - Each card supports loading, unavailable, and populated states
5. Featured/recommended IPO section
   - Reuses `IpoCard`
   - Recommendation rationale slot
   - Placeholder data label when applicable
6. Recent IPO activity
   - Activity list or compact cards
   - Event type, IPO name, timestamp, source/freshness
7. Disclaimer box
8. Shared footer

Mobile: `Mobile / Dashboard`

- Compact navbar with hamburger
- Hero actions stacked vertically
- Summary cards become a two-column or horizontal scroll group
- Featured IPO cards become full-width stacked cards
- Recent activity becomes a vertical list
- Disclaimer remains visible before footer

## 2. Live IPOs Page

Frame: `Desktop / Live IPOs`

1. Shared navbar
2. Page header
   - Title: `Live IPOs`
   - Supporting description
   - Search bar
3. Filter toolbar
   - All
   - Mainboard
   - SME
   - Open
   - Upcoming
   - Closing Soon
   - Sort control
4. Results summary
   - Result count slot
   - Last updated slot
   - Active filter summary
5. IPO results grid/list
   - Reusable `IpoCard`
6. Empty, unavailable, stale, and error states
7. Shared footer

Mobile:

- Search full width below title
- Filters in horizontally scrollable row or filter drawer
- Sort as a separate touch-friendly control
- Cards stack vertically
- Card details may collapse into sections while keeping probability and expected profit prominent

## 3. IPO Details Page

Frame: `Desktop / IPO Details`

1. Shared navbar
2. Breadcrumbs
3. IPO header
   - Company name
   - Symbol
   - IPO type
   - Status badge
   - Watchlist control
4. Key offering stats
   - Price band
   - Issue price
   - Lot size
   - Issue size
5. Action area
   - Apply / Track IPO
   - Watchlist action
   - Action eligibility/status note
6. IPO timeline
   - Opens
   - Subscription
   - Closes
   - Allotment
   - Listing
7. GMP analysis section
   - GMP value
   - GMP percentage
   - GMP history chart
   - Source, timestamp, freshness
   - Unofficial market indicator note
8. Subscription breakdown
   - Retail subscription
   - NII subscription
   - QIB subscription
   - Total subscription
   - Subscription history chart
9. Allotment probability section
   - Estimated allotment probability
   - Probability visualization
   - Confidence indicator
   - Explanation and factors
10. Listing estimate section
   - Expected listing price
   - Expected profit
   - Expected return
   - Investment required
11. Risk section
   - Risk score
   - Risk indicator
   - Risk explanation
12. Important dates
13. Registrar information
14. Calculation breakdown
15. Financial information section
16. Disclaimer box
17. Shared footer

Mobile:

- Header actions remain sticky or immediately accessible
- Key stats become a horizontal scroll or two-column grid
- Timeline becomes a vertical sequence
- Charts use full-width containers
- Prediction results appear before supporting detail
- Apply/Track action is touch-friendly and prominent

## 4. Allotment Predictor

Frame: `Desktop / Allotment Predictor`

1. Shared navbar
2. Page header and purpose statement
3. Predictor form
   - Select IPO
   - Investor category
   - Number of lots
   - Application amount
   - Calculate action
4. Result area
   - Estimated allotment probability
   - Estimated number of applicants
   - Probability explanation
   - Confidence indicator
5. Important assumptions panel
6. Input validation/error states
7. Disclaimer
8. Shared footer

Mobile:

- Single-column form
- Inputs use full width
- Result card appears directly below calculate action
- Probability remains the first and most prominent result
- Assumptions can be collapsible

## 5. Profit Calculator

Frame: `Desktop / Profit Calculator`

1. Shared navbar
2. Page header
3. Calculator form
   - IPO selection
   - Issue price
   - Number of lots
   - Lot size
   - Expected listing price
   - Calculate action
4. Results grid
   - Total investment
   - Expected listing value
   - Estimated profit
   - Expected return percentage
   - Profit per lot
5. Calculation summary
6. Disclaimer: estimate, not guaranteed outcome
7. Shared footer

Mobile:

- Single-column inputs
- Results stack vertically
- Estimated profit and expected return appear first
- Keep calculation summary accessible below results

## 6. IPO Calendar

Frame: `Desktop / IPO Calendar`

1. Shared navbar
2. Page header
3. Calendar navigation
   - Previous period
   - Current period
   - Next period
   - Date navigation control
4. Calendar/date grid
   - IPO event markers
   - Opening date
   - Closing date
   - Allotment date
   - Listing date
5. Upcoming IPO list
   - Company name
   - Event date
   - Event type
   - IPO status indicator
   - View Analysis action
6. Legend using labels and icons, not color alone
7. Empty/unavailable state
8. Shared footer

Mobile:

- Date navigation becomes compact
- Calendar may switch to agenda/list view
- Upcoming events use stacked cards
- Event type and status remain text-labelled

## 7. Watchlist

Frame: `Desktop / Watchlist`

1. Shared navbar
2. Page header
   - Saved IPO count slot
   - Search/filter controls
3. Saved IPO list/table
   - Company name
   - GMP
   - Subscription
   - Allotment probability
   - Expected return
   - IPO status
   - Remove/watchlist control
   - View Analysis action
4. Empty watchlist state
5. Unavailable and stale value states
6. Shared footer

Mobile:

- Rows become full-width cards
- Primary metrics: status, allotment probability, expected return
- Remove control is touch-friendly
- Secondary metrics can expand beneath each card

## Component Library Frame

Frame: `Desktop / Component Library`

Organize components into sections:

1. Navigation
2. Buttons and controls
3. Form elements
4. IPO cards and badges
5. Metrics
6. Charts and visualizations
7. Calculator results
8. States and feedback
9. Disclaimers
10. Responsive variants

For each component, show:

- Default
- Hover
- Focus
- Active
- Disabled
- Loading
- Empty/unavailable
- Error
- Mobile variant

## Placeholder Data Rules

Use only neutral placeholder labels such as:

- `Company Name Placeholder`
- `SYMBOL`
- `PLACEHOLDER DATA`
- `Not available`
- `Source pending`
- `Timestamp pending`

Do not use realistic numeric subscription, GMP, price, probability, profit, or financial values in the design. If a visual sample needs a value slot, use a non-numeric token such as `[subscription value]` or `[amount]`.

## Responsive Layout Rules

- Define desktop and mobile frames separately.
- Preserve the same content hierarchy across breakpoints.
- Use Auto Layout for all repeated groups.
- Convert wide tables to cards or horizontal scrolling on mobile.
- Keep controls touch-friendly on mobile.
- Keep allotment probability and expected profit visible without deep interaction.
- Avoid hiding source, timestamp, freshness, confidence, or disclaimer information.
- Use text labels and icons together for status and risk; do not rely on color alone.
- Use flexible card widths and stacked layouts rather than fixed desktop dimensions.

## Future Styling Handoff

The later Figma styling pass should apply the provided design system consistently to:

- Colors
- Typography
- Spacing
- Borders
- Corner radius
- Shadows
- Buttons
- Cards
- Icons
- Charts
- Badges
- Navigation
- Responsive layouts

The page structure, component names, dynamic fields, and responsive hierarchy above should remain stable during that styling pass.
