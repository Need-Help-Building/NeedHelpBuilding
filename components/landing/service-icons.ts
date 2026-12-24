import { Bot, Compass, Layers, Workflow, type LucideIcon } from "lucide-react";
import type { ServiceIconName } from "@/content/home";

export const serviceIcons: Record<ServiceIconName, LucideIcon> = {
  agents: Bot,
  automation: Workflow,
  engineering: Layers,
  consulting: Compass,
};
