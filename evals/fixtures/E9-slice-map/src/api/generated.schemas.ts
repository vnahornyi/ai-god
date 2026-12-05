import { z } from 'zod';

export const ProductSchema = z.object({
  id: z.string(),
  title: z.string(),
  price: z.number(),
  priceText: z.string(),
});

export type ProductType = z.infer<typeof ProductSchema>;
