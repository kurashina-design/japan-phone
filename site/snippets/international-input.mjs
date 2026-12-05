import { normalize } from "@kurashina-design/japan-phone";

// Numbers written for callers abroad.
const inputs = ["+81-(0)50-3818-1250", "+81 90-1234-5678", "+81-3-5253-8111", "+81 120 123 456", "+810352538111"];
for (const input of inputs) console.log(input, "->", normalize(input)?.national ?? "rejected");
