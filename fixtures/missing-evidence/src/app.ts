import { requireUser } from "./auth";

export const listAppointments = requireUser(async (user) => {
  return user.appointments;
});

