module controller(input clk, input rst, input [7:0] in_a, input [7:0] in_b, output reg [8:0] out_sum, output reg valid);
always @(posedge clk) begin
  if (rst) begin
out_sum <= 9'd0;
valid <= 1'b0;
  end else begin
out_sum <= in_a + in_b;
valid <= 1'b1;
  end
end
endmodule
