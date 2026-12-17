import { ReactNode } from "react"
import * as d3 from "d3"

export interface AnalyticsChartProps {
  data: Array<{ name: string; value: number }>
  height?: number
  width?: number
}

export function AnalyticsChart({
  data,
  height = 300,
  width = 500,
}: AnalyticsChartProps) {
  // Create SVG element
  const svgRef = React.useRef<any>(null)

  React.useEffect(() => {
    if (!svgRef.current) return

    const svg = d3.select(svgRef.current)
    const margin = { top: 20, right: 30, bottom: 40, left: 50 }
    const innerWidth = width - margin.left - margin.right
    const innerHeight = height - margin.top - margin.bottom

    // Clear existing chart
    svg.selectAll("*").remove()

    // Scales
    const x = d3.scaleBand()
      .domain(data.map(d => d.name))
      .range([0, innerWidth])
      .padding(0.2)

    const y = d3.scaleLinear()
      .domain([0, d3.max(data, d => d.value) * 1.1])
      .range([innerHeight, 0])

    // Axes
    svg.append("g")
      .attr("transform", `translate(${margin.left}, ${margin.top})`)
      .call(d3.axisBottom(x))
      .selectAll("text")
      .attr("transform", "rotate(-45)")
      .style("text-anchor", "end")

    svg.append("g")
      .attr("transform", `translate(${margin.left}, ${margin.top})`)
      .call(d3.axisLeft(y))

    // Bars
    svg.selectAll("rect")
      .data(data)
      .enter()
      .append("rect")
      .attr("x", d => margin.left + x(d.name))
      .attr("y", d => margin.top + y(d.value))
      .attr("width", x.bandwidth())
      .attr("height", d => margin.top + innerHeight - y(d.value))
      .attr("fill", "rgb(59 130 246)")
      .attr("rx", 4)
      .attr("ry", 4)

    // Labels
    svg.selectAll("text.value")
      .data(data)
      .enter()
      .append("text")
      .attr("x", d => margin.left + x(d.name) + x.bandwidth() / 2)
      .attr("y", d => margin.top + y(d.value) - 5)
      .attr("text-anchor", "middle")
      .attr("class", "value text-sm font-medium text-gray-900")
      .text(d => d.value)
  }, [data, height, width])

  return (
    <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-4">
      <svg
        ref={svgRef}
        width={width}
        height={height}
        className="block"
      />
    </div>
  )
}