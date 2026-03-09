// src/utils/helpers.js

// 📅 Format Date
export const formatDate = (dateString) => {
  const date = new Date(dateString);
  return date.toLocaleString();
};

// 📦 Format File Size
export const formatFileSize = (bytes) => {
  if (!bytes) return "0 Bytes";

  const sizes = ["Bytes", "KB", "MB", "GB"];
  const i = Math.floor(Math.log(bytes) / Math.log(1024));
  return (
    parseFloat((bytes / Math.pow(1024, i)).toFixed(2)) + " " + sizes[i]
  );
};

// ✂️ Truncate Text
export const truncateText = (text, maxLength = 100) => {
  if (!text) return "";
  return text.length > maxLength
    ? text.substring(0, maxLength) + "..."
    : text;
};

// 📋 Copy To Clipboard
export const copyToClipboard = async (text) => {
  try {
    await navigator.clipboard.writeText(text);
    console.log("Copied to clipboard");
  } catch (err) {
    console.error("Failed to copy:", err);
  }
};

// ⏳ Debounce Function (Important for search / AI typing)
export const debounce = (func, delay = 300) => {
  let timeout;
  return (...args) => {
    clearTimeout(timeout);
    timeout = setTimeout(() => func(...args), delay);
  };
};

// 🎨 Severity Color Helper (for review panel)
export const getSeverityColor = (severity) => {
  switch (severity?.toLowerCase()) {
    case "high":
      return "text-red-600";
    case "medium":
      return "text-yellow-600";
    case "low":
      return "text-green-600";
    default:
      return "text-gray-600";
  }
};

// 🧠 Merge Tailwind Classes Safely
export const classNames = (...classes) => {
  return classes.filter(Boolean).join(" ");
};