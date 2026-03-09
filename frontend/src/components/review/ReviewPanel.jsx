import React from "react";
import IssueCard from "./IssueCard";

const ReviewPanel = ({ review }) => {
  if (!review) return null;

  return (
    <div className="space-y-3">
      <h2 className="text-lg font-semibold">Code Review</h2>
      {review.issues?.map((issue, index) => (
        <IssueCard key={index} issue={issue} />
      ))}
    </div>
  );
};

export default ReviewPanel;