import React, { useState } from "react";
import UploadProject from "../components/project/UploadProject";
import ProjectDetails from "../components/project/ProjectDetails";

const Dashboard = () => {
  const [projects, setProjects] = useState([
    {
      id: "1",
      name: "Smart Billing System",
      description: "AI-powered energy billing system",
      tech_stack: ["FastAPI", "React", "MongoDB"],
    },
  ]);

  const [selectedProject, setSelectedProject] = useState(null);

  const handleUpload = (file) => {
    console.log("Uploaded file:", file);
    // Later → send to backend
  };

  return (
    <div className="p-6 space-y-6">
      <h1 className="text-2xl font-bold">Dashboard</h1>

      <UploadProject onUpload={handleUpload} />

      <div className="grid grid-cols-2 gap-4">
        {projects.map((project) => (
          <div
            key={project.id}
            onClick={() => setSelectedProject(project)}
            className="p-4 bg-white shadow rounded cursor-pointer hover:shadow-lg"
          >
            <h2 className="font-semibold">{project.name}</h2>
            <p className="text-sm text-gray-600">
              {project.tech_stack.join(", ")}
            </p>
          </div>
        ))}
      </div>

      <ProjectDetails project={selectedProject} />
    </div>
  );
};

export default Dashboard;