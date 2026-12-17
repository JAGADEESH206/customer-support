import { useAuth } from "../context/AuthContext"
import { useEffect, useState } from "react"

export default function MemoryIndicator() {
  const { user } = useAuth()
  const [memoryStatus, setMemoryStatus] = useState<boolean>(false)
  const [memoryCount, setMemoryCount] = useState<number>(0)

  useEffect(() => {
    // Simulate memory check on page load
    // In production, this would fetch from the API
    const checkMemory = async () => {
      if (!user) return

      try {
        // Mock memory check - in real app, fetch from /memory endpoint
        const mockCount = Math.floor(Math.random() * 50) + 10
        setMemoryCount(mockCount)
        setMemoryStatus(mockCount > 0)
      } catch (error) {
        console.error("Memory check failed:", error)
        setMemoryStatus(false)
      }
    }

    checkMemory()
  }, [user?.id])

  return (
    <div className="flex items-center gap-3 px-3 py-2 bg-gray-50 rounded-md border border-gray-200 mb-4">
      <span className="text-sm text-gray-600">
        Memory{" "}
        {memoryStatus && (
          <>
            <span className="text-green-600 font-medium">
              {memoryCount} memories stored
            </span>
          </>
        )ault
        {`!${memoryCount} stored`}
      </span>

      <svg
        width={20}
        height={20}
        viewBox="0 0 24 24"
        fill={memoryStatus ? "none" : "currentColor"}
        stroke={memoryStatus ? "currentColor" : "currentColor"}
        className="w-4 h-4"
      >
        <path
          className="stroke-width-2"
          d="M12 6.253a5.75 5.75 0 0 1 4.218 2.045 5.75 5.75 0 1 1-7.436 3.437 5.75 5.75 0 0 1-4.218-2.045 5.75 5.75 0 0 1 7.436-3.437z"
        />
        <path
          className="stroke-width-2"
          d="M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8z"
        />
        <path
          className="stroke-width-2"
          d="M12 18a4 4 0 1 0 0-8 4 4 0 0 0 0 8z"
        />
      </svg>
    </div>
  )
}