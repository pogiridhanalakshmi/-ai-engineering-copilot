import React from "react";

const IssueCard = ({ issue }) => {
  return (
    <div className="border p-3 rounded bg-red-50 shadow-sm">
      <p className="font-semibold text-red-700">{issue.severity}</p>
      <p className="text-sm">{issue.message}</p>
      <p className="text-xs text-gray-500">
        {issue.file} : Line {issue.line}
      </p>
    </div>
  );
};

export default IssueCard;