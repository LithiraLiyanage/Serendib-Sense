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
            stroke="#e3e8e4"
            strokeDasharray="3 3"
            vertical={false}
          />
          <XAxis
            dataKey="name"
            tick={{ fill: '#526a68', fontSize: 11 }}
            axisLine={false}
            tickLine={false}
          />
          <YAxis
            domain={[0, 100]}
            tick={{ fill: '#526a68', fontSize: 11 }}
            tickFormatter={(value) => `${value}%`}
          />
          <Tooltip
            cursor={{ fill: '#edf4f1' }}
            contentStyle={{
              background: '#ffffff',
              border: '1px solid #dce6e2',
              borderRadius: 8,
              color: "#143c3d",
            }}
          />
          <Legend />
          <Bar
            isAnimationActive={!window.matchMedia('(prefers-reduced-motion: reduce)').matches}
            animationDuration={950}
            dataKey="Accuracy"
            fill="#087b7d"
            radius={[6, 6, 0, 0]}
          />
          <Bar
            isAnimationActive={!window.matchMedia('(prefers-reduced-motion: reduce)').matches}
            animationDuration={1100}
            dataKey="Macro F1"
            fill="#d89020"
            radius={[6, 6, 0, 0]}
          />
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}
