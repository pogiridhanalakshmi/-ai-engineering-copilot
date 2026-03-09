import React, { useState } from "react";
import ReviewPanel from "../components/review/ReviewPanel";

const ReviewPage = () => {
  const [review] = useState({
    summary: "Project has security and performance issues.",
    issues: [
      {
        file: "backend/auth.py",
        line: 32,
        severity: "High",
        message: "Password stored without hashing.",
      },
      {
        file: "backend/main.py",
        line: 10,
        severity: "Medium",
        message: "Blocking call detected.",
      },
    ],
  });

  return (
    <div className="p-6 space-y-4">
      <h1 className="text-2xl font-bold">Review Results</h1>
      <p className="text-gray-600">{review.summary}</p>

      <ReviewPanel review={review} />
    </div>
  );
};

export default ReviewPage;