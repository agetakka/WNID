import { z } from "zod";

export const HostModeSchema = z.enum(["HOST_AND_PLAY", "DEDICATED_HOST"]);
export type HostMode = z.infer<typeof HostModeSchema>;

export const ClientCommandSchema = z.object({
  commandId: z.string().min(1),
  type: z.string().min(1),
  expectedVersion: z.number().int().nonnegative(),
  payload: z.record(z.unknown()).default({}),
});
export type ClientCommand = z.infer<typeof ClientCommandSchema>;

export const ServerEventSchema = z.object({
  type: z.string().min(1),
  stateVersion: z.number().int().nonnegative().optional(),
  payload: z.record(z.unknown()).default({}),
});
export type ServerEvent = z.infer<typeof ServerEventSchema>;

// Envelope awal saja; domain rules dan event gameplay akan ditambahkan pada task berikutnya.
export const GamePlaceholderSchema = z.object({
  stateVersion: z.number().int().nonnegative(),
  phase: z.string(),
  rulesState: z.record(z.unknown()).default({}),
});
export type GamePlaceholder = z.infer<typeof GamePlaceholderSchema>;
