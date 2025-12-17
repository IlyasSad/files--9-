"""
Лабораторная работа №8: Управление запасами
Задача 3: Строительство участка железной дороги

Условие:
При строительстве участка железной дороги длиной D=2511 м используют стальной
рельс в виде брусков длиной d=8.1 м каждый. Вес одного метра рельса равен 
p=126 кг. Затраты на хранение рельсов на складе дороги составляют в сутки s=0.92 рубля
за тонну.

Затраты на оформление одного заказа равны =0.95 руб. Доставка грузов на склад
дороги может осуществляться железнодорожным вагоном, вмещающим в себя до =52 т
груза, либо грузовыми машинами, каждая из которых рассчитана max на =10 т груза.

Затраты на использование одного рейса вагона составляют =45 руб., а стоимость одного
рейса грузовой машины =15 руб. Доставка вагоном занимает =1 день, а доставка
грузовыми машинами =1.5 дня. Стройка должна быть закончена не позднее, чем за =22 дня.

Определить:
1) размер заказа рельсов
2) каким видом транспорта выгоднее доставлять заказы
3) с какой периодичностью подавать заказ
4) при каком уровне запаса подавать заказ
5) затраты на УЗ в течение всего периода строительства
"""

import logging
import math
from dataclasses import dataclass
from typing import Tuple
import sys

# Настройка подробного логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(message)s',
    handlers=[
        logging.FileHandler('inventory_management.log', encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


@dataclass
class InventoryParameters:
    """Параметры задачи управления запасами"""
    # Параметры дороги
    D: float  # Длина участка дороги (м)
    d: float  # Длина одного рельса (м)
    p: float  # Вес одного метра рельса (кг)
    
    # Затраты на хранение
    s: float  # Затраты на хранение (руб/тонна/сутки)
    
    # Затраты на заказ
    c_order: float  # Затраты на оформление заказа (руб)
    
    # Параметры транспорта
    # Вагон
    wagon_capacity: float  # Вместимость вагона (т)
    wagon_cost: float  # Стоимость рейса вагона (руб)
    wagon_time: float  # Время доставки вагоном (дни)
    
    # Грузовая машина
    truck_capacity: float  # Вместимость машины (т)
    truck_cost: float  # Стоимость рейса машины (руб)
    truck_time: float  # Время доставки машиной (дни)
    
    # Ограничения
    T: float  # Срок строительства (дни)


class InventoryManagementSolver:
    """Решатель задачи управления запасами"""
    
    def __init__(self, params: InventoryParameters):
        self.params = params
        
        logger.info("="*80)
        logger.info("ЗАДАЧА УПРАВЛЕНИЯ ЗАПАСАМИ")
        logger.info("Строительство участка железной дороги")
        logger.info("="*80)
        
    def print_input_data(self):
        """Вывод исходных данных"""
        logger.info("\n" + "="*80)
        logger.info("ИСХОДНЫЕ ДАННЫЕ ЗАДАЧИ")
        logger.info("="*80)
        
        logger.info("\n📏 ПАРАМЕТРЫ ДОРОГИ И РЕЛЬСОВ:")
        logger.info(f"  Длина участка дороги (D): {self.params.D} м")
        logger.info(f"  Длина одного рельса (d): {self.params.d} м")
        logger.info(f"  Вес одного метра рельса (p): {self.params.p} кг/м")
        
        logger.info("\n💰 ЗАТРАТЫ:")
        logger.info(f"  Затраты на хранение (s): {self.params.s} руб/(тонна·сутки)")
        logger.info(f"  Затраты на оформление заказа: {self.params.c_order} руб")
        
        logger.info("\n🚂 ПАРАМЕТРЫ ТРАНСПОРТА:")
        logger.info(f"  Вагон:")
        logger.info(f"    Вместимость: {self.params.wagon_capacity} т")
        logger.info(f"    Стоимость рейса: {self.params.wagon_cost} руб")
        logger.info(f"    Время доставки: {self.params.wagon_time} дней")
        
        logger.info(f"  Грузовая машина:")
        logger.info(f"    Вместимость: {self.params.truck_capacity} т")
        logger.info(f"    Стоимость рейса: {self.params.truck_cost} руб")
        logger.info(f"    Время доставки: {self.params.truck_time} дней")
        
        logger.info(f"\n⏰ ОГРАНИЧЕНИЯ:")
        logger.info(f"  Срок строительства (T): {self.params.T} дней")
    
    def calculate_total_need(self) -> Tuple[int, float]:
        """
        Расчет общей потребности в рельсах
        
        Returns:
            (количество_рельсов, общий_вес_тонн)
        """
        logger.info("\n" + "="*80)
        logger.info("ШАГ 1: РАСЧЕТ ОБЩЕЙ ПОТРЕБНОСТИ В РЕЛЬСАХ")
        logger.info("="*80)
        
        logger.info("\nОПРЕДЕЛЕНИЕ:")
        logger.info("Общая потребность - это количество рельсов, необходимое для")
        logger.info("строительства всего участка дороги заданной длины.")
        
        # Количество рельсов
        n_rails = math.ceil(self.params.D / self.params.d)
        logger.info(f"\nФормула для количества рельсов:")
        logger.info(f"N = ⌈D / d⌉ (округление вверх)")
        logger.info(f"N = ⌈{self.params.D} / {self.params.d}⌉")
        logger.info(f"N = ⌈{self.params.D / self.params.d:.2f}⌉")
        logger.info(f"N = {n_rails} рельсов")
        
        logger.info("\nПОЯСНЕНИЕ округления вверх:")
        logger.info("Мы округляем вверх, потому что нельзя купить часть рельса.")
        logger.info("Если нужно 310.1 рельса, то нужно заказать 311 рельсов.")
        
        # Общий вес рельсов
        total_length = n_rails * self.params.d
        logger.info(f"\nОбщая длина рельсов:")
        logger.info(f"L_total = N × d = {n_rails} × {self.params.d} = {total_length} м")
        
        total_weight_kg = total_length * self.params.p
        logger.info(f"\nОбщий вес рельсов (в килограммах):")
        logger.info(f"W = L_total × p = {total_length} × {self.params.p} = {total_weight_kg} кг")
        
        total_weight_t = total_weight_kg / 1000
        logger.info(f"\nОбщий вес рельсов (в тоннах):")
        logger.info(f"W = {total_weight_kg} кг / 1000 = {total_weight_t} т")
        
        logger.info(f"\n✓ ИТОГО потребность:")
        logger.info(f"  Количество рельсов: {n_rails} шт")
        logger.info(f"  Общий вес: {total_weight_t:.2f} т")
        
        return n_rails, total_weight_t
    
    def calculate_daily_consumption(self, total_weight_t: float) -> float:
        """
        Расчет среднесуточного потребления
        
        Args:
            total_weight_t: Общий вес материала (т)
            
        Returns:
            Среднесуточное потребление (т/день)
        """
        logger.info("\n" + "="*80)
        logger.info("ШАГ 2: РАСЧЕТ СРЕДНЕСУТОЧНОГО ПОТРЕБЛЕНИЯ")
        logger.info("="*80)
        
        logger.info("\nОПРЕДЕЛЕНИЕ:")
        logger.info("Среднесуточное потребление (λ) - это количество материала,")
        logger.info("которое расходуется в среднем за один день строительства.")
        
        daily_consumption = total_weight_t / self.params.T
        
        logger.info(f"\nФормула:")
        logger.info(f"λ = W / T")
        logger.info(f"где:")
        logger.info(f"  W = {total_weight_t:.2f} т - общая потребность")
        logger.info(f"  T = {self.params.T} дней - период строительства")
        
        logger.info(f"\nРасчет:")
        logger.info(f"λ = {total_weight_t:.2f} / {self.params.T} = {daily_consumption:.4f} т/день")
        
        logger.info(f"\n✓ Среднесуточное потребление: {daily_consumption:.4f} т/день")
        
        return daily_consumption
    
    def calculate_optimal_order_size_EOQ(self, total_weight_t: float, daily_consumption: float) -> float:
        """
        Расчет оптимального размера заказа по формуле Уилсона (EOQ)
        
        Args:
            total_weight_t: Общая потребность (т)
            daily_consumption: Среднесуточное потребление (т/день)
            
        Returns:
            Оптимальный размер заказа (т)
        """
        logger.info("\n" + "="*80)
        logger.info("ШАГ 3: РАСЧЕТ ОПТИМАЛЬНОГО РАЗМЕРА ЗАКАЗА (EOQ)")
        logger.info("="*80)
        
        logger.info("\nОПРЕДЕЛЕНИЕ:")
        logger.info("Оптимальный размер заказа (Economic Order Quantity, EOQ) - это")
        logger.info("количество товара, которое следует заказывать для минимизации")
        logger.info("общих затрат на управление запасами (затраты на заказ + хранение).")
        
        logger.info("\n📐 ФОРМУЛА УИЛСОНА (EOQ):")
        logger.info("       ___________")
        logger.info("      /  2 × λ × K")
        logger.info("Q* = √  ─────────")
        logger.info("           h")
        logger.info("\nгде:")
        logger.info("  Q* - оптимальный размер заказа (т)")
        logger.info("  λ  - интенсивность потребления (т/день)")
        logger.info("  K  - затраты на оформление одного заказа (руб)")
        logger.info("  h  - затраты на хранение единицы товара в единицу времени (руб/(т·день))")
        
        # Параметры
        lambda_val = daily_consumption
        K = self.params.c_order
        h = self.params.s  # руб/(т·сутки)
        
        logger.info(f"\nИСХОДНЫЕ ДАННЫЕ:")
        logger.info(f"  λ = {lambda_val:.4f} т/день")
        logger.info(f"  K = {K} руб")
        logger.info(f"  h = {h} руб/(т·день)")
        
        # Расчет
        numerator = 2 * lambda_val * K
        logger.info(f"\nРАСЧЕТ ПО ШАГАМ:")
        logger.info(f"1. Числитель: 2 × λ × K = 2 × {lambda_val:.4f} × {K} = {numerator:.4f}")
        
        fraction = numerator / h
        logger.info(f"2. Дробь: (2 × λ × K) / h = {numerator:.4f} / {h} = {fraction:.4f}")
        
        Q_opt = math.sqrt(fraction)
        logger.info(f"3. Квадратный корень: √{fraction:.4f} = {Q_opt:.4f} т")
        
        logger.info(f"\n✓ Оптимальный размер заказа (Q*): {Q_opt:.4f} т")
        
        logger.info("\nЭКОНОМИЧЕСКИЙ СМЫСЛ:")
        logger.info(f"Заказывая по {Q_opt:.2f} тонн, мы минимизируем сумму:")
        logger.info("  - Затрат на оформление заказов (чем больше заказ, тем реже заказываем)")
        logger.info("  - Затрат на хранение (чем больше заказ, тем больше храним)")
        
        return Q_opt
    
    def compare_transport(self, Q_opt: float) -> Tuple[str, int, float]:
        """
        Сравнение видов транспорта и выбор оптимального
        
        Args:
            Q_opt: Оптимальный размер заказа (т)
            
        Returns:
            (тип_транспорта, количество_рейсов, стоимость_доставки)
        """
        logger.info("\n" + "="*80)
        logger.info("ШАГ 4: ВЫБОР ОПТИМАЛЬНОГО ВИДА ТРАНСПОРТА")
        logger.info("="*80)
        
        logger.info("\nОПРЕДЕЛЕНИЕ:")
        logger.info("Нужно выбрать транспорт, который обеспечит минимальные затраты")
        logger.info("на доставку одного заказа, учитывая:")
        logger.info("  - Стоимость одного рейса")
        logger.info("  - Вместимость транспорта")
        logger.info("  - Время доставки (должно уложиться в срок)")
        
        # ВАГОН
        logger.info("\n" + "-"*80)
        logger.info("ВАРИАНТ 1: ЖЕЛЕЗНОДОРОЖНЫЙ ВАГОН")
        logger.info("-"*80)
        
        logger.info(f"\nХарактеристики вагона:")
        logger.info(f"  Вместимость: {self.params.wagon_capacity} т")
        logger.info(f"  Стоимость рейса: {self.params.wagon_cost} руб")
        logger.info(f"  Время доставки: {self.params.wagon_time} день")
        
        n_wagons = math.ceil(Q_opt / self.params.wagon_capacity)
        logger.info(f"\nРасчет количества рейсов:")
        logger.info(f"N_вагонов = ⌈Q* / Вместимость⌉")
        logger.info(f"N_вагонов = ⌈{Q_opt:.4f} / {self.params.wagon_capacity}⌉")
        logger.info(f"N_вагонов = ⌈{Q_opt / self.params.wagon_capacity:.4f}⌉")
        logger.info(f"N_вагонов = {n_wagons} рейса")
        
        wagon_delivery_cost = n_wagons * self.params.wagon_cost
        logger.info(f"\nСтоимость доставки одного заказа:")
        logger.info(f"C_вагон = N_вагонов × Стоимость_рейса")
        logger.info(f"C_вагон = {n_wagons} × {self.params.wagon_cost}")
        logger.info(f"C_вагон = {wagon_delivery_cost} руб")
        
        # ГРУЗОВАЯ МАШИНА
        logger.info("\n" + "-"*80)
        logger.info("ВАРИАНТ 2: ГРУЗОВЫЕ МАШИНЫ")
        logger.info("-"*80)
        
        logger.info(f"\nХарактеристики грузовой машины:")
        logger.info(f"  Вместимость: {self.params.truck_capacity} т")
        logger.info(f"  Стоимость рейса: {self.params.truck_cost} руб")
        logger.info(f"  Время доставки: {self.params.truck_time} дня")
        
        n_trucks = math.ceil(Q_opt / self.params.truck_capacity)
        logger.info(f"\nРасчет количества рейсов:")
        logger.info(f"N_машин = ⌈Q* / Вместимость⌉")
        logger.info(f"N_машин = ⌈{Q_opt:.4f} / {self.params.truck_capacity}⌉")
        logger.info(f"N_машин = ⌈{Q_opt / self.params.truck_capacity:.4f}⌉")
        logger.info(f"N_машин = {n_trucks} рейсов")
        
        truck_delivery_cost = n_trucks * self.params.truck_cost
        logger.info(f"\nСтоимость доставки одного заказа:")
        logger.info(f"C_машины = N_машин × Стоимость_рейса")
        logger.info(f"C_машины = {n_trucks} × {self.params.truck_cost}")
        logger.info(f"C_машины = {truck_delivery_cost} руб")
        
        # СРАВНЕНИЕ
        logger.info("\n" + "="*80)
        logger.info("СРАВНЕНИЕ ВАРИАНТОВ:")
        logger.info("="*80)
        
        logger.info(f"\n{'Критерий':<30} {'Вагон':<20} {'Машины':<20}")
        logger.info("-"*70)
        logger.info(f"{'Количество рейсов':<30} {n_wagons:<20} {n_trucks:<20}")
        logger.info(f"{'Стоимость доставки (руб)':<30} {wagon_delivery_cost:<20} {truck_delivery_cost:<20}")
        logger.info(f"{'Время доставки (дни)':<30} {self.params.wagon_time:<20} {self.params.truck_time:<20}")
        
        # Выбор оптимального варианта
        if wagon_delivery_cost < truck_delivery_cost:
            selected = "wagon"
            n_trips = n_wagons
            delivery_cost = wagon_delivery_cost
            delivery_time = self.params.wagon_time
            logger.info(f"\n✓ ВЫБОР: ЖЕЛЕЗНОДОРОЖНЫЙ ВАГОН")
            logger.info(f"  Причина: Стоимость доставки {wagon_delivery_cost} руб < {truck_delivery_cost} руб")
        else:
            selected = "truck"
            n_trips = n_trucks
            delivery_cost = truck_delivery_cost
            delivery_time = self.params.truck_time
            logger.info(f"\n✓ ВЫБОР: ГРУЗОВЫЕ МАШИНЫ")
            logger.info(f"  Причина: Стоимость доставки {truck_delivery_cost} руб < {wagon_delivery_cost} руб")
        
        logger.info(f"\nИТОГОВЫЕ ПАРАМЕТРЫ ДОСТАВКИ:")
        logger.info(f"  Количество рейсов на заказ: {n_trips}")
        logger.info(f"  Стоимость доставки заказа: {delivery_cost} руб")
        logger.info(f"  Время доставки: {delivery_time} дней")
        
        return selected, n_trips, delivery_cost
    
    def calculate_order_frequency(self, Q_opt: float, daily_consumption: float, 
                                  delivery_time: float) -> Tuple[float, int]:
        """
        Расчет периодичности заказов и количества заказов
        
        Args:
            Q_opt: Оптимальный размер заказа (т)
            daily_consumption: Среднесуточное потребление (т/день)
            delivery_time: Время доставки (дни)
            
        Returns:
            (период_между_заказами, количество_заказов)
        """
        logger.info("\n" + "="*80)
        logger.info("ШАГ 5: ПЕРИОДИЧНОСТЬ ПОДАЧИ ЗАКАЗОВ")
        logger.info("="*80)
        
        logger.info("\nОПРЕДЕЛЕНИЕ:")
        logger.info("Период между заказами - это промежуток времени между моментами")
        logger.info("подачи двух последовательных заказов.")
        
        period = Q_opt / daily_consumption
        logger.info(f"\nФормула:")
        logger.info(f"t* = Q* / λ")
        logger.info(f"где:")
        logger.info(f"  Q* = {Q_opt:.4f} т - оптимальный размер заказа")
        logger.info(f"  λ = {daily_consumption:.4f} т/день - среднесуточное потребление")
        
        logger.info(f"\nРасчет:")
        logger.info(f"t* = {Q_opt:.4f} / {daily_consumption:.4f} = {period:.4f} дней")
        
        logger.info(f"\n✓ Период между заказами: {period:.2f} дней")
        
        logger.info("\nЭКОНОМИЧЕСКИЙ СМЫСЛ:")
        logger.info(f"Каждые {period:.2f} дня нужно подавать новый заказ на {Q_opt:.2f} тонн.")
        
        # Количество заказов
        n_orders = math.ceil(self.params.T / period)
        logger.info(f"\nКоличество заказов за период строительства:")
        logger.info(f"N_заказов = ⌈T / t*⌉")
        logger.info(f"N_заказов = ⌈{self.params.T} / {period:.4f}⌉")
        logger.info(f"N_заказов = ⌈{self.params.T / period:.4f}⌉")
        logger.info(f"N_заказов = {n_orders}")
        
        logger.info(f"\n✓ За {self.params.T} дней строительства нужно сделать {n_orders} заказов")
        
        return period, n_orders
    
    def calculate_reorder_point(self, daily_consumption: float, delivery_time: float) -> float:
        """
        Расчет уровня запаса для повторного заказа (точка заказа)
        
        Args:
            daily_consumption: Среднесуточное потребление (т/день)
            delivery_time: Время доставки (дни)
            
        Returns:
            Точка заказа (т)
        """
        logger.info("\n" + "="*80)
        logger.info("ШАГ 6: ТОЧКА ЗАКАЗА (УРОВЕНЬ ПОВТОРНОГО ЗАКАЗА)")
        logger.info("="*80)
        
        logger.info("\nОПРЕДЕЛЕНИЕ:")
        logger.info("Точка заказа (reorder point, ROP) - это уровень запаса, при")
        logger.info("достижении которого необходимо подать новый заказ, чтобы товар")
        logger.info("прибыл до того, как запас полностью закончится.")
        
        reorder_point = daily_consumption * delivery_time
        
        logger.info(f"\nФормула:")
        logger.info(f"ROP = λ × L")
        logger.info(f"где:")
        logger.info(f"  λ = {daily_consumption:.4f} т/день - среднесуточное потребление")
        logger.info(f"  L = {delivery_time} дней - время доставки (lead time)")
        
        logger.info(f"\nРасчет:")
        logger.info(f"ROP = {daily_consumption:.4f} × {delivery_time} = {reorder_point:.4f} т")
        
        logger.info(f"\n✓ Точка заказа: {reorder_point:.4f} т")
        
        logger.info("\nЭКОНОМИЧЕСКИЙ СМЫСЛ:")
        logger.info(f"Когда запас снизится до {reorder_point:.2f} тонн, нужно подать заказ.")
        logger.info(f"За {delivery_time} дней доставки будет израсходовано {reorder_point:.2f} т,")
        logger.info(f"и к моменту прибытия заказа запас будет близок к нулю.")
        
        return reorder_point
    
    def calculate_total_inventory_costs(self, Q_opt: float, n_orders: int,
                                       delivery_cost: float, daily_consumption: float) -> dict:
        """
        Расчет общих затрат на управление запасами
        
        Args:
            Q_opt: Оптимальный размер заказа (т)
            n_orders: Количество заказов
            delivery_cost: Стоимость доставки одного заказа (руб)
            daily_consumption: Среднесуточное потребление (т/день)
            
        Returns:
            Словарь с компонентами затрат
        """
        logger.info("\n" + "="*80)
        logger.info("ШАГ 7: РАСЧЕТ ОБЩИХ ЗАТРАТ НА УПРАВЛЕНИЕ ЗАПАСАМИ")
        logger.info("="*80)
        
        logger.info("\nОПРЕДЕЛЕНИЕ:")
        logger.info("Общие затраты на управление запасами (Total Cost, TC) включают:")
        logger.info("  1. Затраты на оформление заказов")
        logger.info("  2. Затраты на доставку")
        logger.info("  3. Затраты на хранение запасов")
        
        # 1. Затраты на оформление заказов
        logger.info("\n" + "-"*80)
        logger.info("1. ЗАТРАТЫ НА ОФОРМЛЕНИЕ ЗАКАЗОВ")
        logger.info("-"*80)
        
        ordering_cost = self.params.c_order * n_orders
        logger.info(f"C_оформление = Стоимость_заказа × Количество_заказов")
        logger.info(f"C_оформление = {self.params.c_order} × {n_orders} = {ordering_cost} руб")
        
        # 2. Затраты на доставку
        logger.info("\n" + "-"*80)
        logger.info("2. ЗАТРАТЫ НА ДОСТАВКУ")
        logger.info("-"*80)
        
        total_delivery_cost = delivery_cost * n_orders
        logger.info(f"C_доставка = Стоимость_доставки_заказа × Количество_заказов")
        logger.info(f"C_доставка = {delivery_cost} × {n_orders} = {total_delivery_cost} руб")
        
        # 3. Затраты на хранение
        logger.info("\n" + "-"*80)
        logger.info("3. ЗАТРАТЫ НА ХРАНЕНИЕ")
        logger.info("-"*80)
        
        logger.info("\nМОДЕЛЬ ХРАНЕНИЯ:")
        logger.info("Предполагаем, что запас изменяется линейно от Q* до 0.")
        logger.info("Средний уровень запаса = Q* / 2")
        
        avg_inventory = Q_opt / 2
        logger.info(f"\nСредний уровень запаса:")
        logger.info(f"Q_средний = Q* / 2 = {Q_opt:.4f} / 2 = {avg_inventory:.4f} т")
        
        holding_cost = avg_inventory * self.params.s * self.params.T
        logger.info(f"\nЗатраты на хранение:")
        logger.info(f"C_хранение = Q_средний × h × T")
        logger.info(f"где:")
        logger.info(f"  Q_средний = {avg_inventory:.4f} т")
        logger.info(f"  h = {self.params.s} руб/(т·день)")
        logger.info(f"  T = {self.params.T} дней")
        logger.info(f"\nC_хранение = {avg_inventory:.4f} × {self.params.s} × {self.params.T}")
        logger.info(f"C_хранение = {holding_cost:.2f} руб")
        
        # Общие затраты
        logger.info("\n" + "="*80)
        logger.info("ИТОГОВЫЕ ЗАТРАТЫ")
        logger.info("="*80)
        
        total_cost = ordering_cost + total_delivery_cost + holding_cost
        
        logger.info(f"\n{'Статья затрат':<40} {'Сумма (руб)':<15} {'%':<10}")
        logger.info("-"*65)
        logger.info(f"{'Оформление заказов':<40} {ordering_cost:<15.2f} {ordering_cost/total_cost*100:<10.2f}")
        logger.info(f"{'Доставка':<40} {total_delivery_cost:<15.2f} {total_delivery_cost/total_cost*100:<10.2f}")
        logger.info(f"{'Хранение':<40} {holding_cost:<15.2f} {holding_cost/total_cost*100:<10.2f}")
        logger.info("-"*65)
        logger.info(f"{'ИТОГО':<40} {total_cost:<15.2f} {100:<10.2f}")
        
        logger.info(f"\n✓ ОБЩИЕ ЗАТРАТЫ НА УПРАВЛЕНИЕ ЗАПАСАМИ: {total_cost:.2f} руб")
        
        return {
            'ordering_cost': ordering_cost,
            'delivery_cost': total_delivery_cost,
            'holding_cost': holding_cost,
            'total_cost': total_cost
        }
    
    def solve(self) -> dict:
        """Решение задачи"""
        logger.info("\n" + "#"*80)
        logger.info("#" + " "*78 + "#")
        logger.info("#" + " "*20 + "РЕШЕНИЕ ЗАДАЧИ УПРАВЛЕНИЯ ЗАПАСАМИ" + " "*22 + "#")
        logger.info("#" + " "*78 + "#")
        logger.info("#"*80)
        
        # Вывод исходных данных
        self.print_input_data()
        
        # Шаг 1: Общая потребность
        n_rails, total_weight_t = self.calculate_total_need()
        
        # Шаг 2: Среднесуточное потребление
        daily_consumption = self.calculate_daily_consumption(total_weight_t)
        
        # Шаг 3: Оптимальный размер заказа
        Q_opt = self.calculate_optimal_order_size_EOQ(total_weight_t, daily_consumption)
        
        # Шаг 4: Выбор транспорта
        transport_type, n_trips, delivery_cost = self.compare_transport(Q_opt)
        delivery_time = self.params.wagon_time if transport_type == "wagon" else self.params.truck_time
        
        # Шаг 5: Периодичность заказов
        period, n_orders = self.calculate_order_frequency(Q_opt, daily_consumption, delivery_time)
        
        # Шаг 6: Точка заказа
        reorder_point = self.calculate_reorder_point(daily_consumption, delivery_time)
        
        # Шаг 7: Общие затраты
        costs = self.calculate_total_inventory_costs(Q_opt, n_orders, delivery_cost, daily_consumption)
        
        # Итоговая сводка
        self.print_final_summary({
            'n_rails': n_rails,
            'total_weight_t': total_weight_t,
            'daily_consumption': daily_consumption,
            'Q_opt': Q_opt,
            'transport_type': transport_type,
            'n_trips': n_trips,
            'delivery_cost': delivery_cost,
            'delivery_time': delivery_time,
            'period': period,
            'n_orders': n_orders,
            'reorder_point': reorder_point,
            'costs': costs
        })
        
        return {
            'Q_opt': Q_opt,
            'transport_type': transport_type,
            'period': period,
            'reorder_point': reorder_point,
            'total_cost': costs['total_cost']
        }
    
    def print_final_summary(self, results: dict):
        """Вывод итоговой сводки"""
        logger.info("\n" + "="*80)
        logger.info("ИТОГОВАЯ СВОДКА РЕШЕНИЯ")
        logger.info("="*80)
        
        logger.info("\n📋 ОТВЕТЫ НА ВОПРОСЫ ЗАДАЧИ:")
        logger.info("-"*80)
        
        logger.info(f"\n1️⃣  РАЗМЕР ЗАКАЗА РЕЛЬСОВ:")
        logger.info(f"   Q* = {results['Q_opt']:.4f} т = {results['Q_opt']:.2f} тонн")
        logger.info(f"   Это оптимальное количество рельсов, которое следует заказывать")
        logger.info(f"   каждый раз для минимизации общих затрат.")
        
        transport_name = "Железнодорожный вагон" if results['transport_type'] == "wagon" else "Грузовые машины"
        logger.info(f"\n2️⃣  ВИД ТРАНСПОРТА:")
        logger.info(f"   {transport_name}")
        logger.info(f"   Количество рейсов на заказ: {results['n_trips']}")
        logger.info(f"   Стоимость доставки заказа: {results['delivery_cost']} руб")
        logger.info(f"   Время доставки: {results['delivery_time']} дней")
        
        logger.info(f"\n3️⃣  ПЕРИОДИЧНОСТЬ ПОДАЧИ ЗАКАЗА:")
        logger.info(f"   t* = {results['period']:.2f} дней")
        logger.info(f"   Заказы нужно подавать каждые {results['period']:.2f} дня")
        logger.info(f"   Всего заказов за период: {results['n_orders']}")
        
        logger.info(f"\n4️⃣  УРОВЕНЬ ЗАПАСА ДЛЯ ПОВТОРНОГО ЗАКАЗА:")
        logger.info(f"   ROP = {results['reorder_point']:.4f} т = {results['reorder_point']:.2f} тонн")
        logger.info(f"   Когда запас снизится до этого уровня, нужно подать новый заказ.")
        
        logger.info(f"\n5️⃣  ОБЩИЕ ЗАТРАТЫ НА УПРАВЛЕНИЕ ЗАПАСАМИ:")
        logger.info(f"   Оформление заказов: {results['costs']['ordering_cost']:.2f} руб")
        logger.info(f"   Доставка: {results['costs']['delivery_cost']:.2f} руб")
        logger.info(f"   Хранение: {results['costs']['holding_cost']:.2f} руб")
        logger.info(f"   ─────────────────────────────────")
        logger.info(f"   ИТОГО: {results['costs']['total_cost']:.2f} руб")
        
        logger.info("\n" + "="*80)
        logger.info("ОБЩАЯ ИНФОРМАЦИЯ О ПРОЕКТЕ")
        logger.info("="*80)
        logger.info(f"  Длина дороги: {self.params.D} м")
        logger.info(f"  Количество рельсов: {results['n_rails']} шт")
        logger.info(f"  Общий вес: {results['total_weight_t']:.2f} т")
        logger.info(f"  Срок строительства: {self.params.T} дней")
        logger.info(f"  Среднесуточное потребление: {results['daily_consumption']:.4f} т/день")
        
        logger.info("\n" + "="*80)
        logger.info("Все результаты сохранены в файл: inventory_management.log")
        logger.info("="*80)


def main():
    """Основная функция"""
    
    logger.info("\n" + "#"*80)
    logger.info("#" + " "*78 + "#")
    logger.info("#" + " "*15 + "ЛАБОРАТОРНАЯ РАБОТА №8: УПРАВЛЕНИЕ ЗАПАСАМИ" + " "*18 + "#")
    logger.info("#" + " "*20 + "Задача 3: Строительство железной дороги" + " "*17 + "#")
    logger.info("#" + " "*78 + "#")
    logger.info("#"*80 + "\n")
    
    # Создание параметров задачи
    params = InventoryParameters(
        # Параметры дороги
        D=2511,      # Длина участка дороги (м)
        d=8.1,       # Длина одного рельса (м)
        p=126,       # Вес одного метра рельса (кг)
        
        # Затраты
        s=0.92,      # Затраты на хранение (руб/т/сутки)
        c_order=0.95,  # Затраты на оформление заказа (руб)
        
        # Вагон
        wagon_capacity=52,   # т
        wagon_cost=45,       # руб
        wagon_time=1,        # дней
        
        # Грузовая машина
        truck_capacity=10,   # т
        truck_cost=15,       # руб
        truck_time=1.5,      # дней
        
        # Ограничения
        T=22  # Срок строительства (дни)
    )
    
    # Решение задачи
    solver = InventoryManagementSolver(params)
    results = solver.solve()
    
    logger.info("\n" + "="*80)
    logger.info("ПРОГРАММА ЗАВЕРШЕНА УСПЕШНО")
    logger.info("="*80)


if __name__ == "__main__":
    main()
