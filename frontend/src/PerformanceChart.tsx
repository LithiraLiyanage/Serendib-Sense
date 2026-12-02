import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Legend,
} from 'recharts'

type ChartDatum = { name: string; Accuracy: number; 'Macro F1': number }

export default function PerformanceChart({ data }: { data: ChartDatum[] }) {
  return (
    <div className="chart-container">
      <ResponsiveContainer width="100%" height="100%">
        <BarChart
          data={data}
          margin={{ top: 15, right: 15, left: 0, bottom: 15 }}
        >
          <CartesianGrid
            stroke="#233638"
            strokeDasharray="3 3"
            vertical={false}
          />
          <XAxis
            dataKey="name"
            tick={{ fill: '#9bb1b2', fontSize: 11 }}
            axisLine={false}
            tickLine={false}
          />
          <YAxis
            domain={[0, 100]}
            tick={{ fill: '#9bb1b2', fontSize: 11 }}
            tickFormatter={(value) => `${value}%`}
          />
          <Tooltip
            cursor={{ fill: '#203637' }}
            contentStyle={{
              background: '#132528',
              border: '1px solid #345457',
              borderRadius: 10,
            }}
          />
          <Legend />
          <Bar
            dataKey="Accuracy"
            fill="#2dd4bf"
            radius={[6, 6, 0, 0]}
          />
          <Bar
            dataKey="Macro F1"
            fill="#818cf8"
            radius={[6, 6, 0, 0]}
          />
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}
