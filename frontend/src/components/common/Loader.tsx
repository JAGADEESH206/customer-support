import { useState, useEffect } from "react"

export default function Loader({
  className = "flex items-center justify-center h-64",
  isLoading = true,
}: {
  className?: string
  isLoading?: boolean
}) {
  return (
    <div className={className}>
      {isLoading && (
        <div className="animate-spin rounded-full border-4 border-blue-500 border-t w-16 h-16">
        </div>
      )}
      {!isLoading && <div className="w-full" />}
    </div>
  )
}