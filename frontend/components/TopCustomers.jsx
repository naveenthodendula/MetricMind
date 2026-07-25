"use client";

export default function TopCustomers({ customers }) {
  return (
    <div className="overflow-x-auto">

      <table className="w-full">

        <thead>

          <tr className="border-b">

            <th className="text-left py-3">
              Customer
            </th>

            <th className="text-right py-3">
              Sales
            </th>

            <th className="text-right py-3">
              Profit
            </th>

          </tr>

        </thead>

        <tbody>

          {customers.map((customer, index) => (

            <tr
              key={index}
              className="border-b hover:bg-gray-50 transition"
            >

              <td className="py-3 font-medium">
                {customer.Customer}
              </td>

              <td className="py-3 text-right">

                $
                {customer.Sales.toLocaleString()}

              </td>

              <td className="py-3 text-right text-green-600 font-semibold">

                $
                {customer.Profit.toLocaleString()}

              </td>

            </tr>

          ))}

        </tbody>

      </table>

    </div>
  );
}