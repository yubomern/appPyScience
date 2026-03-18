describe("Counter Component", () => {
  beforeEach(() => {
    cy.visit("http://localhost:5173");
  });

  it("renders counter", () => {
    cy.contains("Counter: 0").should("exist");
  });

  it("increments counter", () => {
    cy.get("button").contains("+1").click();
    cy.contains("Counter: 1").should("exist");
  });

  it("decrements counter", () => {
    cy.get("button").contains("-1").click();
    cy.contains("Counter: -1").should("exist");
  });

  it("resets counter", () => {
    cy.get("button").contains("+1").click();
    cy.get("button").contains("Reset").click();
    cy.contains("Counter: 0").should("exist");
  });
});