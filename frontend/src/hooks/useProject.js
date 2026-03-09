import { useState } from "react";
import axios from "axios";

const API = "http://localhost:8000/api";

export const useProject = () => {
  const [projects, setProjects] = useState([]);
  const [selectedProject, setSelectedProject] = useState(null);
  const [loading, setLoading] = useState(false);

  const fetchProjects = async () => {
    setLoading(true);
    try {
      const res = await axios.get(`${API}/projects`);
      setProjects(res.data);
    } catch (err) {
      console.error("Error fetching projects:", err);
    } finally {
      setLoading(false);
    }
  };

  const uploadProject = async (file) => {
    const formData = new FormData();
    formData.append("file", file);

    try {
      await axios.post(`${API}/projects/upload`, formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      await fetchProjects();
    } catch (err) {
      console.error("Upload failed:", err);
    }
  };

  return {
    projects,
    selectedProject,
    loading,
    fetchProjects,
    uploadProject,
    setSelectedProject,
  };
};