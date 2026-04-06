`timescale 1ns/1ps
module tb_controller;
  reg clk = 0;
  reg rst = 1;
  reg [7:0] in_a = 0;
  reg [7:0] in_b = 0;
  wire [8:0] out_sum;
  wire valid;
  controller dut(.clk(clk), .rst(rst), .in_a(in_a), .in_b(in_b), .out_sum(out_sum), .valid(valid));
  always #5 clk = ~clk;
  initial begin
#10 rst = 0;
in_a = 8'd11; in_b = 8'd22;
#10;
in_a = 8'd100; in_b = 8'd23;
#10;
if (valid !== 1'b1) begin
  $display("FAIL valid");
  $finish(1);
end
if (out_sum !== 9'd123) begin
  $display("FAIL sum=%0d", out_sum);
  $finish(1);
end
$display("PASS out_sum=%0d", out_sum);
$finish;
  end
endmodule
