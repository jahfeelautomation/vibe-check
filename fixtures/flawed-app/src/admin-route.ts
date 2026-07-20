import { database } from "./database";

export async function deleteCustomer(customerId: string) {
  return database.customers.delete(customerId);
}

