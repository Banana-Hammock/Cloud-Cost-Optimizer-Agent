import "./Dashboard.css";

import {
  LineChart,
  Line,
  PieChart,
  Pie,
  Cell,
  Tooltip,
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Legend,
} from "recharts";

import {
  FaServer,
  FaMoneyBillWave,
  FaCloud,
  FaChartLine,
  FaExclamationTriangle,
  FaRobot,
} from "react-icons/fa";

import {
  spendTrend,
  serviceData,
  providerData,
  resourceData,
  anomalies,
  insights,
} from "./data";

const COLORS = [
  "#8B1E3F",
  "#B03052",
  "#D64B70",
  "#E27D9B",
  "#C62828",
];

export default function Dashboard() {
  return (
    <div className="dashboard">

      <aside className="sidebar">

        <ul>
          <li>Dashboard</li>
          <li>Recommendations</li>
          <li>Analytics</li>
          <li>History</li>
          <li>Models</li>
        </ul>

      </aside>

      <main className="content">

        <div className="topbar">
          <h1>Cloud Cost Optimizer Agent</h1>
        </div>

        {/* KPI Cards */}

        <div className="kpis">

          <div className="card">
            <FaMoneyBillWave />
            <h3>Total Spend</h3>
            <p>$48.16K</p>
          </div>

          <div className="card">
            <FaChartLine />
            <h3>Potential Savings</h3>
            <p>$503</p>
          </div>

          <div className="card">
            <FaServer />
            <h3>Resources</h3>
            <p>204</p>
          </div>

          <div className="card">
            <FaCloud />
            <h3>Efficiency</h3>
            <p>91%</p>
          </div>

          <div className="card">
            <FaExclamationTriangle />
            <h3>Anomalies</h3>
            <p>14</p>
          </div>

          <div className="card">
            <FaRobot />
            <h3>ML Confidence</h3>
            <p>99.3%</p>
          </div>

        </div>        

        {/* Charts */}

        <div className="dashboardMiddle">

            <div className="chartGrid">

                {/* Spend Trend */}

                <div className="panel trend">

                    <h3>Monthly Spend Trend</h3>

                    <ResponsiveContainer width="100%" height={330}>

                        <LineChart data={spendTrend}>

                            <CartesianGrid strokeDasharray="4 4" />

                            <XAxis
                                dataKey="month"
                                label={{
                                    value: "Month",
                                    position: "insideBottom",
                                    offset: -5,
                                }}
                            />

                            <YAxis
                                label={{
                                    value: "Cost ($)",
                                    angle: -90,
                                    position: "insideLeft",
                                }}
                            />

                            <Tooltip />

                            <Legend />

                            <Line
                                type="monotone"
                                dataKey="cost"
                                stroke="#8B1E3F"
                                strokeWidth={3}
                                name="Cloud Spend"
                            />

                        </LineChart>

                    </ResponsiveContainer>

                </div>

                {/* Spend by Service */}

                <div className="panel service">

                    <h3>Spend by Service</h3>

                    <ResponsiveContainer width="100%" height={330}>

                        <PieChart>

                            <Pie
                                data={serviceData}
                                dataKey="value"
                                nameKey="name"
                                outerRadius={95}
                            >
                                {serviceData.map((entry, index) => (
                                    <Cell
                                        key={index}
                                        fill={COLORS[index % COLORS.length]}
                                    />
                                ))}
                            </Pie>

                            <Tooltip />

                            <Legend />

                        </PieChart>

                    </ResponsiveContainer>

                </div>

                {/* Provider */}

                <div className="panel provider">

                    <h3>Spend by Cloud Provider</h3>

                    <ResponsiveContainer width="100%" height={330}>

                        <BarChart data={providerData}>

                            <CartesianGrid strokeDasharray="3 3" />

                            <XAxis dataKey="provider" />

                            <YAxis />

                            <Tooltip />

                            <Legend />

                            <Bar
                                dataKey="value"
                                fill="#8B1E3F"
                                radius={[6, 6, 0, 0]}
                            />

                        </BarChart>

                    </ResponsiveContainer>

                </div>

                {/* Resource Distribution */}

                <div className="panel resource">

                    <h3>Resources by Type</h3>

                    <ResponsiveContainer width="100%" height={330}>

                        <PieChart>

                            <Pie
                                data={resourceData}
                                dataKey="value"
                                nameKey="name"
                                outerRadius={95}
                            >
                                {resourceData.map((entry, index) => (
                                    <Cell
                                        key={index}
                                        fill={COLORS[index % COLORS.length]}
                                    />
                                ))}
                            </Pie>

                            <Tooltip />

                            <Legend />

                        </PieChart>

                    </ResponsiveContainer>

                </div>

            </div>

            <div className="panel summaryPanel">

                <h3>ML Recommendation Summary</h3>

                <div className="summaryCard keep">
                    <h2>118</h2>
                    <span>KEEP</span>
                </div>

                <div className="summaryCard alter">
                    <h2>51</h2>
                    <span>DOWNSIZE</span>
                </div>

                <div className="summaryCard review">
                    <h2>22</h2>
                    <span>REVIEW</span>
                </div>

                <div className="summaryCard shutdown">
                    <h2>13</h2>
                    <span>SHUTDOWN SCHEDULE</span>
                </div>

            </div>

        </div>
        {/* Bottom Section */}

        <div className="bottomSection">

          {/* Resource Recommendation Table */}

          <div className="panel tablePanel">

            <h3>Top Cost Anomalies</h3>

            <table className="recommendationTable">

              <thead>

                <tr>

                  <th>Resource</th>

                  <th>Monthly Cost</th>

                  <th>ML Recommendation</th>

                </tr>

              </thead>

              <tbody>

                {anomalies.map((item, index) => (

                  <tr key={index}>

                    <td>{item.name}</td>

                    <td>${item.cost}</td>

                    <td>
                        <span
                            className={`badge ${
                            {
                                KEEP: "keep",
                                DOWNSIZE: "downsize",
                                REVIEW: "review",
                                SHUTDOWN_SCHEDULE: "shutdown",
                            }[item.recommendation]
                            }`}
                        >
                            {item.recommendation.replace("_", " ")}
                        </span>
                        </td>

                  </tr>

                ))}

              </tbody>

            </table>

          </div>

          {/* AI Insight Panel */}

          <div className="panel insightsPanel">

            <h3>AI Insights</h3>

            <div className="insightContainer">

              {insights.map((item, index) => (

                <div
                    className="insightCard"
                    key={index}
                    >
                    <span className="insightBullet"></span>

                    <span className="insightText">{item}</span>

                    </div>

              ))}

            </div>

          </div>

        </div>

      </main>

    </div>
  );
}