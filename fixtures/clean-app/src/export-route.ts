import { requireAdmin } from "./auth";
import { exportCustomers } from "./customers";

export const customerExport = requireAdmin(async () => exportCustomers());

