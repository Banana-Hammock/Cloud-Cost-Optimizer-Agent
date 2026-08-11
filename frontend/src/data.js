export const spendTrend = [
  { month: "Jan", cost: 4200 },
  { month: "Feb", cost: 5100 },
  { month: "Mar", cost: 4800 },
  { month: "Apr", cost: 5600 },
  { month: "May", cost: 6200 },
  { month: "Jun", cost: 5900 },
  { month: "Jul", cost: 6700 },
];

export const serviceData = [
  { name: "VM", value: 40 },
  { name: "Storage", value: 20 },
  { name: "Database", value: 18 },
  { name: "Networking", value: 12 },
  { name: "Others", value: 10 },
];

export const providerData = [
  { provider: "Azure", value: 55 },
  { provider: "AWS", value: 30 },
  { provider: "GCP", value: 15 },
];

export const resourceData = [
  { name: "VM", value: 95 },
  { name: "Storage", value: 48 },
  { name: "Database", value: 37 },
  { name: "Network", value: 24 },
];

export const anomalies = [
  {
    name: "VM-Prod-01",
    cost: 1450,
    recommendation: "REVIEW",
  },
  {
    name: "SQL-East",
    cost: 1320,
    recommendation: "DOWNSIZE",
  },
  {
    name: "Storage-Archive",
    cost: 1180,
    recommendation: "DOWNSIZE",
  },
  {
    name: "VM-Test",
    cost: 980,
    recommendation: "KEEP",
  },
  {
    name: "Gateway-01",
    cost: 910,
    recommendation: "SHUTDOWN_SCHEDULE",
  },
];

export const insights = [
  "Virtual Machines account for 40% of total cloud spend.",
  "58 resources require optimization.",
  "Estimated savings of $503 can be achieved.",
  "Azure contributes over half of total expenditure.",
  "Most anomalies originate from compute resources.",
];