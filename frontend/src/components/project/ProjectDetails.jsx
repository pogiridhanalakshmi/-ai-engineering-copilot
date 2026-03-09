import React from "react";

const ProjectDetails = ({ project }) => {
  if (!project) return null;

  return (
    <div className="p-4 bg-white shadow rounded">
      <h2 className="text-xl font-semibold">{project.name}</h2>
      <p className="text-gray-600 mt-2">{project.description}</p>
      <p className="mt-2 text-sm text-gray-500">
        Tech Stack: {project.tech_stack?.join(", ")}
      </p>
    </div>
  );
};

export default ProjectDetails;