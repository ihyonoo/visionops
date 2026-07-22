import { describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";

describe("classification UI source", () => {
  it("exposes the YOLO classification model catalog", () => {
    const source = readFileSync("src/pages/ProjectDetailPage.tsx", "utf-8");

    for (const family of ["yolo26", "yolo11", "yolov8"]) {
      for (const size of ["n", "s", "m", "l", "x"]) {
        expect(source).toContain(`${family}${size}-cls`);
      }
    }
  });

  it("renders a classification ranking for classification predictions", () => {
    const source = readFileSync("src/pages/ProjectDetailPage.tsx", "utf-8");
    expect(source).toContain("prediction-ranking");
  });
});
